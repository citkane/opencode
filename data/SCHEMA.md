# Database schema

The executable form is the `SCHEMA` string in `src/data/db.py`; this document is its human-readable
form. The two must agree.

The git vocabulary (root, leaf, branch, tree, ancestor, descendant) is declared in TERMS (Data domain)
and scoped to the data domain.

## The decision registry (the "stale" map)

`decision_node` — every structured decision item is a row; the uid is one global sequence (auto-incremented,
never reused); the stale flag lives here, one place. A
domain read joins to only fresh decisions (`stale = false`); the version chain is followed to find the
fresh head (if any); the stale rows are an audit trail, user-eyes-only.

| column | type | unique key | description |
|--- | --- | --- |--- |
| uid | `int` | global | the node; the essential coupler |
| domain | `str` | | the item's scope domain |
| section | `str` | | the item's section within the domain |
| stale | `bool` | | the stale rows are an audit trail of aborted process — the agent MUST NOT see them during a normal session |
| created | `int` | | timestamp in s from epoch |
| superseded_by | `int or NULL` | partial unique (when not NULL) | the successor's uid on a supersession; NULL on the fresh head or a discard |

Invariants: the version chain is linear (no fork, no merge, no self); acyclicity is a code-check on
insert. A well-formed chain has one terminal — the fresh head, or a stale discard; the `stale` flag
disambiguates the two NULL successors.

## The pointer edge table (the derivation DAG)

`pointer_edge` — one row per direct edge, parent → child (the child is built on the parent). Reachability
is derived by query, never stored. Stale propagates parent → child: a step-back flags a node and its
**descendants**; its **ancestors** are never flagged.

| column | type | unique key | description |
|---|---|---|---|
| id | `int` | table | |
| parent_uid | `int` | | the base the child is built on |
| relation | `str` | | `part-of` / `depends-on` / `derived-from` |
| child_uid | `int or NULL` | | the child, when it is a decision node |
| child_symbol | `str or NULL` | | the child, when it is a leaf external symbol (stops the walk, never flagged) |
| symbol_kind | `str or NULL` | | `bd_code` / `face` / `anchor` — the type of `child_symbol` |

Invariants: exactly one of `child_uid` / `child_symbol` is set; `symbol_kind` set exactly when
`child_symbol` is; edges unique per target class; acyclicity is a code-check on insert.

## The read interface and indexes

`v_fresh_decisions` — the fresh-read interface; a domain read adds `WHERE domain = …`. Descendant /
ancestor lookups and the version-chain re-point are queries in `db.py`, not views.

Indexes: `(domain, stale)` the fresh read · `(superseded_by)` the version-chain re-point · `(parent_uid)`
the descendant lookup · `(child_uid)` the ancestor lookup · two partial uniques for edge uniqueness per
target class.

SQLite: recursive CTEs derive the reachability; single writer; no materialized views and no enforced
acyclicity (both honored by derivation and the code-check on insert).

## Incidents

### Report
`incident_report`

| column | type | unique key | description |
|---|---|---|---|
| uid | `int` | global | the incident's node (`domain = 'incidents'`, `section = 'report'`) |
| time | `int` | | the incident's write time in s from epoch |
| session | `str` | | the session id the incident occurred in |
| branch | `str` | | the git branch at the time |
| git | `str` | | the branch's git hashes (HEAD; any baseline / commit the reconstruction names) |
| trace_db | `str` | | the trace DB location |
| host | `str` | | the host binary |
| face | `str` | | the suspected face(s) — `error` / `confusion` / `corruption`, comma joined |
| summary | `str` | | the report prose — the re-framed title + description; the title verbatim (the row→source-entry anchor) |
| timeline | `list[str]` | | the recorded sequence of events with references (JSON array) |
| files | `list[str]` | | the byte-capture file copy location + sha, the corruption face's source (JSON array) |
| pending | `bool` | | has the incident been analysed? |

### Investigation
`incident_investigation`

| column | type | unique key | description |
|---|---|---|---|
| uid | `int` | global | the investigation's node (`domain = 'incidents'`, `section = 'investigation'`) |
| report_uid | `int` | | the subject report; also a `derived-from` edge in the DAG (report → investigation) |
| face | `str` | | the face set the analysis found; comma joined |
| conclusion | `str` | | the investigation result prose |
| proof | `list[str]` | | the proven facts with backing evidence (JSON array) |
| clues | `list[str]` | | the search terms, wildcard terms, etc (JSON array) |
| patterns | `list[str]` | | the observed user / model behavioural patterns (JSON array) |
| verdict | `bool` | | was a bug found? |

## Extraction

#### [section]

| column | type | unique key | description |
|---|---|---|---|

## Transform

#### [section]

| column | type | unique key | description |
|---|---|---|---|

## Load

#### [section]

| column | type | unique key | description |
|---|---|---|---|

## Production

#### [section]

| column | type | unique key | description |
|---|---|---|---|
