
import json
import sqlite3
from pathlib import Path

# the schema

# the registry: the uid is the database's single global sequence (auto-incremented, never reused);
# the partial-unique successor keeps the version chain linear (no fork, no merge)
DECISION_NODE = """
CREATE TABLE IF NOT EXISTS decision_node (
    uid           INTEGER PRIMARY KEY AUTOINCREMENT,
    domain        TEXT NOT NULL,
    section       TEXT NOT NULL,
    stale         INTEGER NOT NULL DEFAULT 0 CHECK (stale IN (0, 1)),
    created       INTEGER NOT NULL,
    superseded_by INTEGER REFERENCES decision_node (uid)
                   CHECK (superseded_by IS NULL OR superseded_by <> uid)
);
CREATE INDEX IF NOT EXISTS idx_node_domain_stale ON decision_node (domain, stale);
CREATE UNIQUE INDEX IF NOT EXISTS uidx_node_successor
    ON decision_node (superseded_by) WHERE superseded_by IS NOT NULL;
"""

# the derivation DAG: parent -> child (the child is built on the parent); stale propagates parent -> child
POINTER_EDGE = """
CREATE TABLE IF NOT EXISTS pointer_edge (
    id           INTEGER PRIMARY KEY,
    parent_uid   INTEGER NOT NULL REFERENCES decision_node (uid),
    relation     TEXT NOT NULL CHECK (relation IN ('part-of', 'depends-on', 'derived-from')),
    child_uid    INTEGER REFERENCES decision_node (uid),
    child_symbol TEXT CHECK (child_symbol IS NULL OR child_symbol <> ''),
    symbol_kind  TEXT CHECK (symbol_kind IS NULL OR symbol_kind IN ('bd_code', 'face', 'anchor')),
    CHECK ((child_uid IS NULL) <> (child_symbol IS NULL)),
    CHECK ((child_symbol IS NULL) = (symbol_kind IS NULL))
);
CREATE INDEX IF NOT EXISTS idx_edge_parent ON pointer_edge (parent_uid);
CREATE INDEX IF NOT EXISTS idx_edge_child_uid ON pointer_edge (child_uid) WHERE child_uid IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS uidx_edge_uid
    ON pointer_edge (parent_uid, relation, child_uid) WHERE child_uid IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS uidx_edge_symbol
    ON pointer_edge (parent_uid, relation, child_symbol) WHERE child_symbol IS NOT NULL;
"""

# the child tables take their uid from the registry; they never mint one
INCIDENT_REPORT = """
CREATE TABLE IF NOT EXISTS incident_report (
    uid      INTEGER NOT NULL UNIQUE REFERENCES decision_node (uid),
    time     INTEGER NOT NULL,
    session  TEXT,
    branch   TEXT,
    git      TEXT,
    trace_db TEXT,
    host     TEXT,
    face     TEXT,
    summary  TEXT,
    timeline TEXT,
    files    TEXT,
    pending  INTEGER NOT NULL DEFAULT 1 CHECK (pending IN (0, 1))
);
"""

INCIDENT_INVESTIGATION = """
CREATE TABLE IF NOT EXISTS incident_investigation (
    uid        INTEGER NOT NULL UNIQUE REFERENCES decision_node (uid),
    report_uid INTEGER NOT NULL REFERENCES decision_node (uid),
    face       TEXT,
    conclusion TEXT,
    proof      TEXT,
    clues      TEXT,
    patterns   TEXT,
    verdict    INTEGER NOT NULL CHECK (verdict IN (0, 1))
);
"""

# views

V_FRESH_DECISIONS = """
CREATE VIEW IF NOT EXISTS v_fresh_decisions AS
SELECT uid, domain, section, created FROM decision_node WHERE stale = 0;
"""

# the full schema: the tables and the views
TABLES = (DECISION_NODE, POINTER_EDGE, INCIDENT_REPORT, INCIDENT_INVESTIGATION)
VIEWS = (V_FRESH_DECISIONS,)
SCHEMA = "\n".join(TABLES + VIEWS)


# the state seam

# the repo root, read at call time so the test scenario can rebind it
ROOT = Path(__file__).resolve().parents[2]


def db_path() -> Path:
    return ROOT / "data" / "data.sqlite"


# a connection to the state, the schema applied; autocommit - a unit is one statement,
# a composition's steps are sequential rather than transactional
def open_db() -> sqlite3.Connection:
    path = db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path, autocommit=True)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


# the registry

# mint a registry uid; the node starts a fresh version chain
def insert_node(domain: str, section: str, created: int) -> int:
    cur = open_db().execute(
        "INSERT INTO decision_node (domain, section, created) VALUES (?, ?, ?)",
        (domain, section, created),
    )
    return cur.lastrowid


# the stale flag per uid of the domain's registry nodes; an absent uid is not in the map
def stale_by_uid(uids: list[int], domain: str) -> dict[int, bool]:
    if not uids:
        return {}
    rows = open_db().execute(
        f"SELECT uid, stale FROM decision_node WHERE domain = ? AND uid IN ({_in(uids)})",
        [domain, *uids],
    )
    return {uid: bool(stale) for uid, stale in rows}


def domain_by_uid(uids: list[int]) -> dict[int, str]:
    if not uids:
        return {}
    rows = open_db().execute(f"SELECT uid, domain FROM decision_node WHERE uid IN ({_in(uids)})", uids)
    return {uid: domain for uid, domain in rows}


def mark_stale(uids: list[int]) -> None:
    if not uids:
        return
    open_db().execute(f"UPDATE decision_node SET stale = 1 WHERE uid IN ({_in(uids)})", uids)


# the version chain: from a (possibly stale) uid, follow superseded_by to its terminal
# (the fresh head, or a discard)
REPOINT = """
WITH RECURSIVE chain AS (
    SELECT uid, superseded_by FROM decision_node WHERE uid = :uid
    UNION ALL
    SELECT d.uid, d.superseded_by
    FROM decision_node d
    JOIN chain c ON d.uid = c.superseded_by
)
SELECT d.uid, d.domain, d.section, d.stale
FROM chain c
JOIN decision_node d USING (uid)
WHERE c.superseded_by IS NULL
"""


# the derivation DAG

RELATIONS = ("part-of", "depends-on", "derived-from")


def link(parent_uid: int, child_uid: int, relation: str) -> None:
    open_db().execute(
        "INSERT INTO pointer_edge (parent_uid, relation, child_uid) VALUES (?, ?, ?)",
        (parent_uid, relation, child_uid),
    )


# descendants: transitive children over the uid edges - the set a step-back flags stale;
# a leaf symbol stops the walk
DESCENDANTS = """
WITH RECURSIVE closure (uid) AS (
    SELECT :uid
    UNION
    SELECT e.child_uid
    FROM pointer_edge e
    JOIN closure c ON e.parent_uid = c.uid
    WHERE e.child_uid IS NOT NULL
)
SELECT uid FROM closure
"""


def descendants(uid: int) -> list[int]:
    return [row[0] for row in open_db().execute(DESCENDANTS, {"uid": uid})]


# ancestors: transitive parents over the uid edges - what a node is built on; never flagged by a step-back
ANCESTORS = """
WITH RECURSIVE closure (uid) AS (
    SELECT :uid
    UNION
    SELECT e.parent_uid
    FROM pointer_edge e
    JOIN closure c ON e.child_uid = c.uid
)
SELECT uid FROM closure
"""


def ancestors(uid: int) -> list[int]:
    return [row[0] for row in open_db().execute(ANCESTORS, {"uid": uid})]


# the incident's report

def insert_report(uid: int, time: int, session: str, branch: str, git: str, trace_db: str,
                  host: str, face: str, summary: str, timeline: list[str], files: list[str]) -> None:
    open_db().execute(
        "INSERT INTO incident_report (uid, time, session, branch, git, trace_db, host, face, "
        "summary, timeline, files) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (uid, time, session, branch, git, trace_db, host, face, summary,
         json.dumps(timeline), json.dumps(files)),
    )


def set_report_pending(uid: int, pending: bool) -> None:
    open_db().execute("UPDATE incident_report SET pending = ? WHERE uid = ?", (1 if pending else 0, uid))


# the report's template fields for the REASONING snippet; None when the report is absent
def report_fields(uid: int) -> dict | None:
    row = open_db().execute(
        "SELECT time, summary, face, pending FROM incident_report WHERE uid = ?", (uid,)
    ).fetchone()
    if row is None:
        return None
    return {"time": str(row[0]), "summary": row[1], "face": row[2], "pending": row[3] == 1}


# the report's full row, timeline and files decoded; None when the report is absent
def report_row(uid: int) -> dict | None:
    row = open_db().execute(
        "SELECT uid, time, session, branch, git, trace_db, host, face, summary, timeline, files, pending "
        "FROM incident_report WHERE uid = ?",
        (uid,),
    ).fetchone()
    if row is None:
        return None
    return {
        "uid": row[0],
        "time": row[1],
        "session": row[2],
        "branch": row[3],
        "git": row[4],
        "trace_db": row[5],
        "host": row[6],
        "face": row[7],
        "summary": row[8],
        "timeline": json.loads(row[9]),
        "files": json.loads(row[10]),
        "pending": row[11] == 1,
    }


# the incident's investigation

def insert_investigation(uid: int, report_uid: int, face: str, conclusion: str,
                         proof: list[str], clues: list[str], patterns: list[str], verdict: bool) -> None:
    open_db().execute(
        "INSERT INTO incident_investigation (uid, report_uid, face, conclusion, proof, clues, "
        "patterns, verdict) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (uid, report_uid, face, conclusion, json.dumps(proof), json.dumps(clues),
         json.dumps(patterns), 1 if verdict else 0),
    )


# the helper

def _in(uids: list[int]) -> str:
    return ", ".join("?" for _ in uids)
