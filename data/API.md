# API — the connection to the source code

Arranged by domain/subdomain; the calling code is in corresponding `src` directory locations.

Model facing strings are defined by the `src/voice.py` file and its variants, the `domain_voice.py` files.
These define a contractual string "voice" for the agent to expect.

Returned values are either data to be read from shell, or voices describing what has occured in code.
e.g. An error will be returned as a formatted string describing the issue.

## The database

The data domain owns `data.sqlite` (this directory, untracked, created at genesis). The schema is a
derivation DAG (parent → child) plus a version chain; reachability is derived, never stored; defined in SCHEMA.

---
## data
---

```python
def link_decision(parent_uid: int, child_uid: int, relation: str) -> str
```
Records a parent → child edge in the derivation DAG (node → node; leaf-symbol edges are attribution refs).

| slot | type | contract |
|---|---|---|
| parent_uid | `int` | the base the child is built on |
| child_uid | `int` | the child node |
| relation | `str` | `part-of` / `depends-on` / `derived-from` |
| returns | `str` | voice |


```python
def get_descendants(uid: int) -> list[int]
```
Returns every descendant — what is built on the `uid`.

| slot | type | contract |
|---|---|---|
| uid | `int` | the source node |
| returns | `list[int]` | the `uid` and its descendants (transitive children) |


```python
def get_ancestors(uid: int) -> list[int]
```
Returns every ancestor — what the `uid` is built on.

| slot | type | contract |
|---|---|---|
| uid | `int` | the source node |
| returns | `list[int]` | the `uid` and its ancestors (transitive parents) |


---
### stale
---

Types:
- `Stale` = `{domain: str, list[int]}`

```python
def diff_stale(domain: str) -> list[int]
```
Returns uids of decisions that the domain's REASONING file carries but which have been marked as stale (retired).

| slot | type | contract |
|---|---|---|
| domain | `str` | the item's domain |
| returns | `list[int]` | the stale uids |


```python
def retire_decisions(uids: list[int]) -> Stale
```
Marks the given uid(s) and their descendants as stale; returns the full affected set.

| slot | type | contract |
|---|---|---|
| uids | `list[int]` | the uids to retire |
| returns | `Stale` | every uid marked stale |


---
### reasoning
---

**Types:**
- `Snippet` = `{ uid: int; data: dict[str, str] }`
- `Snippets` = `{ section: str; list[Snippet] }`

The mechanism is template-agnostic: each domain provides the headers of its own REASONING
sections before first use.

```python
def register_template(domain: str, section: str, uid_label: str, fields: list[tuple[str, str]]) -> None
```
Registers a domain's REASONING section headers with the mechanism.

| slot | type | contract |
|---|---|---|
| domain | `str` | the domain providing the headers |
| section | `str` | the domain's section |
| uid_label | `str` | the block's uid line label |
| fields | `list[tuple[str, str]]` | the (label, key) pairs, in declared order |
| returns | `None` | |


```python
def scaffold(domain: str, sections: list[str]) -> str
```
Creates a domain's REASONING file from its sections.

| slot | type | contract |
|---|---|---|
| domain | `str` | the domain whose REASONING file is created |
| sections | `list[string]` | the domain's section template |
| returns | `str` | the file's path |


```python
def get_snippets(domain: str) -> Snippets
```
Returns the snippets in the domain's REASONING file.

| slot | type | contract |
|---|---|---|
| domain | `str` | the domain whose REASONING file is read |
| returns | `Snippets` | the snippets the file carries (empty when the file is absent) |


```python
def get_snippet(domain: str, uid: int) -> Snippet
```
Returns a snippet from the domain's REASONING file.

| slot | type | contract |
|---|---|---|
| domain | `str` | the domain whose REASONING file is read |
| uid | `int` | the snippet to retrieve |
| returns | `Snippet` | the snippet |


```python
def write_snippet(domain: str, section: str, uid: int, data: dict[str, str]) -> str
```
Adds/replaces a snippet to `section` of the domain's REASONING file, keyed by the uid.
| slot | type | contract |
|---|---|---|
| domain | `str` | the domain whose REASONING file is written |
| section | `str` | the section of the file the snippet belongs to |
| uid | `int` | the item the snippet documents |
| data | `dict[str, str]` | the template's slot values |
| returns | `str` | voice |


```python
def delete_snippets(domain: str, uids: list[int]) -> list[int] | str
```
Deletes snippets from the domain's REASONING file; a file that is absent, or not its
template's structure, is refused with a voice.

| slot | type | contract |
|---|---|---|
| domain | `str` | the target domain whose REASONING file is edited |
| uids | `list[int]` | the uids to find and delete if found |
| returns | `list[int] | str` | the uids deleted; a voice on refusal |


```python
def audit_file(domain: str, sections: list[string]) -> str
```
Audits the domain's REASONING file structure against its template, and its data against the database for consistency;
Fixes fixable file issues in place and/or returns the file/data issue description for inferred reasoning.

| slot | type | contract |
|---|---|---|
| domain | `str` | the domain whose REASONING file is audited |
| sections | `list[string]` | the domain's section template |
| returns | `str` | voice |


---
### incidents
---

```python
def save_report(
    time: int,
    session: str,
    branch: str,
    git: str,
    trace_db: str,
    host: str,
    face: str,
    summary: str,
    timeline: list[str],
    files: list[str]
) -> dict[str, str]
```
Commits a report to DB; the uid is assigned at creation.

| slot | type | contract |
|---|---|---|
| time | `int` | time of writing in s from epoch |
| session | `str` | The session id the incident occurred in |
| branch | `str` | The source git branch the incident occurred from |
| git | `str` | The git repo/hash the incident originated from |
| trace_db | `str` | Location of the harness DB |
| host | `str` | binary the harness was running |
| face | `str` | csv of the suspected face(s) |
| summary | `str` | incident summary |
| timeline | `list[str]` | incident event timeline |
| files | `list[str]` | File copies of byte targets + sha |
| returns | `dict[str,str]` | the assigned uid and the populated reasoning template fields |


```python
def update_report(uid: int, pending: bool) -> dict[str, str]
```
Updates a report status.

| slot | type | contract |
|---|---|---|
| uid | `int` | |
| pending | `bool` | Flags the incident as pending or done |
| returns | `dict[str,str]` | the populated reasoning template fields |


```python
def fetch_report(uid: int) -> data
```
Retrieve report data from database.

| slot | type | contract |
|---|---|---|
| uid | `int` | The incident uid |
| returns | data | All incident data in shell |


```python
def save_investigation(
    report_uid: int,
    face: str,
    conclusion: str,
    proof: list[str],
    clues: list[str],
    patterns: list[str],
    verdict: bool
) -> dict[str, str]
```
Commits an investigation to DB; the uid is assigned at creation.

| slot | type | contract |
|---|---|---|
| report_uid | `int` | The investigated report |
| face | `str` | csv of the suspected face(s) |
| conclusion | `str` | investigation prose |
| proof | `list[str]` | the list of proven facts with backing evidence |
| clues | `list[str]` | search terms, wildcard terms, etc |
| patterns | `list[str]` | observed user / model behavioural patterns surrounding the incident |
| verdict | `bool` | Was a bug found? |
| returns | `dict[str,str]` | the assigned uid and the populated reasoning template fields |


