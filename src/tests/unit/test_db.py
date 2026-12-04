# the database's seams: the registry, the derivation DAG, and the incident rows

import sqlite3

from data import db


# the registry

# the registry mints the database's single global sequence
def test_insert_node_sequence(m):
    assert (db.insert_node("a", "s", 1), db.insert_node("b", "s", 2), db.insert_node("a", "s", 3)) == (1, 2, 3)


# the stale flag is read per uid, scoped to the domain
def test_stale_by_uid(m):
    a, b = db.insert_node("x", "s", 1), db.insert_node("x", "s", 2)
    y = db.insert_node("y", "s", 3)
    db.mark_stale([b, y])
    assert db.stale_by_uid([a, b, y], "x") == {a: False, b: True}
    assert db.stale_by_uid([], "x") == {}


# the stale flag lands per uid, and only there
def test_mark_stale(m):
    a, b = db.insert_node("x", "s", 1), db.insert_node("x", "s", 2)
    db.mark_stale([a])
    assert db.stale_by_uid([a, b], "x") == {a: True, b: False}
    db.mark_stale([])


# the domain map carries the present uids; an absent uid is not in the map
def test_domain_by_uid(m):
    a, b = db.insert_node("x", "s", 1), db.insert_node("y", "s", 2)
    assert db.domain_by_uid([a, b, 99]) == {a: "x", b: "y"}


# a node has one successor: a second is rejected
def test_successor_no_fork(m):
    a, b, c = db.insert_node("a", "s", 1), db.insert_node("a", "s", 2), db.insert_node("a", "s", 3)
    conn = m.db()
    conn.execute("UPDATE decision_node SET superseded_by = ? WHERE uid = ?", (c, a))
    try:
        conn.execute("UPDATE decision_node SET superseded_by = ? WHERE uid = ?", (c, b))
        raise AssertionError("a forked successor was accepted")
    except sqlite3.IntegrityError:
        pass


# the derivation DAG

# an edge to an unregistered uid is rejected
def test_link_requires_registry_nodes(m):
    a = db.insert_node("a", "s", 1)
    try:
        db.link(a, 99, "part-of")
        raise AssertionError("an edge to an absent node was accepted")
    except sqlite3.IntegrityError:
        pass


# the same edge twice is rejected
def test_link_duplicate_rejected(m):
    a, b = db.insert_node("a", "s", 1), db.insert_node("a", "s", 2)
    db.link(a, b, "part-of")
    try:
        db.link(a, b, "part-of")
        raise AssertionError("a duplicate edge was accepted")
    except sqlite3.IntegrityError:
        pass


# an edge carries a uid or a symbol, never both, never neither
def test_edge_exactly_one_target(m):
    a, b = db.insert_node("a", "s", 1), db.insert_node("a", "s", 2)
    conn = m.db()
    try:
        conn.execute(
            "INSERT INTO pointer_edge (parent_uid, relation, child_uid, child_symbol) "
            "VALUES (?, 'part-of', ?, 'RD')",
            (a, b),
        )
        raise AssertionError("an edge with two targets was accepted")
    except sqlite3.IntegrityError:
        pass
    try:
        conn.execute("INSERT INTO pointer_edge (parent_uid, relation) VALUES (?, 'part-of')", (a,))
        raise AssertionError("an edge without a target was accepted")
    except sqlite3.IntegrityError:
        pass


# the relation's check rejects an undeclared relation
def test_link_relation_check(m):
    a, b = db.insert_node("a", "s", 1), db.insert_node("a", "s", 2)
    try:
        db.link(a, b, "nope")
        raise AssertionError("an undeclared relation was accepted")
    except sqlite3.IntegrityError:
        pass


# the walk is transitive, and carries its source
def test_walk_chain(m):
    a, b, c = db.insert_node("a", "s", 1), db.insert_node("a", "s", 2), db.insert_node("a", "s", 3)
    db.link(a, b, "part-of")
    db.link(b, c, "depends-on")
    assert set(db.descendants(a)) == {a, b, c}
    assert set(db.ancestors(c)) == {a, b, c}


# a node reached twice is reported once
def test_walk_diamond_dedupes(m):
    a, b, c, d = (db.insert_node("a", "s", i) for i in (1, 2, 3, 4))
    db.link(a, b, "part-of")
    db.link(a, c, "part-of")
    db.link(b, d, "derived-from")
    db.link(c, d, "derived-from")
    assert sorted(db.descendants(a)) == sorted([a, b, c, d])


# the walk ends at a leaf symbol: it carries no uid to follow
def test_walk_symbol_leaf_stops(m):
    a = db.insert_node("a", "s", 1)
    m.db().execute(
        "INSERT INTO pointer_edge (parent_uid, relation, child_symbol, symbol_kind) "
        "VALUES (?, 'derived-from', 'RD', 'bd_code')",
        (a,),
    )
    assert db.descendants(a) == [a]


# the incident rows

# the row's lists cross the boundary as JSON, and its pending flag as a word
def test_report_round_trip(m):
    uid = db.insert_node("incidents", "report", 1000)
    db.insert_report(uid, 1000, "ses", "branch", "repo@abc", "trace.db", "host", "error",
                     "a summary", ["t1", "t2"], ["f1"])
    assert db.report_row(uid) == {
        "uid": uid, "time": 1000, "session": "ses", "branch": "branch", "git": "repo@abc",
        "trace_db": "trace.db", "host": "host", "face": "error", "summary": "a summary",
        "timeline": ["t1", "t2"], "files": ["f1"], "pending": True,
    }
    db.set_report_pending(uid, False)
    assert db.report_fields(uid) == {"time": "1000", "summary": "a summary", "face": "error", "pending": False}
    assert db.report_row(99) is None
    assert db.report_fields(99) is None


# the verdict's truth lands as its flag
def test_investigation_verdict(m):
    report = db.insert_node("incidents", "report", 1000)
    uid = db.insert_node("incidents", "investigation", 1001)
    db.insert_investigation(uid, report, "error", "the bug", ["p"], ["c"], ["pat"], True)
    verdict = m.db().execute(
        "SELECT verdict FROM incident_investigation WHERE uid = ?", (uid,)
    ).fetchone()[0]
    assert verdict == 1
