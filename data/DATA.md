# DATA — the database API

user note: The process schema remains draft process untill the DATA implementation stage resolves it to formalised
definititions and tables.

## The database

`data.sqlite` (this directory, untracked).
The DB schema is a tree (a forest / DAG) with a closure table.

## The process schema

DATA owns the union of every domain's state. 

### The stale/pointer graph (whole-system mechanism)

The re-derivation safety property, whole-system: the reasoning↔fact dependency is explicit data, so a step-back's
affected whole is computed by traversal, not recollected. It is not a single domain's mechanism — every domain exercises
it; the full census of the decision items is the convergence stage.

#### The decision registry (the UID node table)

The union of every domain's decision items — the node table; every structured decision item is a row here. The stale
flag lives here, one place.

- uid — the UID (the node; the essential coupler).
- domain — the domain (extraction / incidents / load / production / …).
- kind — the item's kind within the domain (the incident-report, the incident-analysis, the pool-member, the
  load-instance, the production-claim, …).
- stale — active (false) / stale (true); stale is kept, not deleted — the footprint of the previous reasoning,
  meta-information for re-architecting.
- created — the timestamp.
- superseded_by — the uid of the replacement, where there is one.

The flag is single-sourced: a domain read joins to the registry (stale = false); "flag the whole shadow from any UID" is
one traversal landing in one column.

#### The pointer edge table (the interdependency map)

The stored pointer — the prose→fact / fact→fact links, first-class and extractable, not free text. The traversal walks
this.

- from_uid — the node the pointer leaves.
- to_ref — the node / code the pointer lands on; a typed ref (a uid, a BD code, a face code, the anchor).
- relation — part-of / depends-on / derived-from.

#### The stale rule, the read, the traversal, the step-back

- the stale rule — the commit writes the active item (stale = false); the superseded item is kept as stale = true (write
  active, keep the prior as stale, never delete).
- the read — the bright line: a read is scoped to stale = false; the stale items are absent from the read set (kept,
  user-eyes-only).
- the traversal — a node marked stale propagates to closure over the pointer edges (what it points at, and what they
  point at, transitively); the affected whole is the closure.
- the step-back — delete a UID from REASONING (the ephemeral control point) → the node is flagged stale → the closure is
  flagged (the DB) → the dependent REASONING prose in every domain is deleted.

### Extraction

#### The loop

| column | what it is |
|---|---|
| `uid` | the loop's UID (the node) |
| `parent_uid` | the enclosing node (null for a top-level loop) |
| `rounds` | the count this loop dispatches — a field per loop, not a constant |
| `status` | open / closed |

#### The round

| column | what it is |
|---|---|
| `uid` | the round's UID |
| `parent_uid` | the loop's uid |
| `member_uid` | the pool member (mandate) the round runs under |
| `field_spec` | the field size / context / per-group |

#### The scout report (the report)

| column | what it is |
|---|---|
| `uid` | the report row's UID |
| `parent_uid` | the round's uid |
| … | the mark columns (part key, clue, cls, N tag, quote, noise label, etc) |

#### The verdict (the director's decision)

| column | what it is |
|---|---|
| `uid` | the verdict's UID (per run; a re-run takes a fresh uid) |
| `parent_uid` | the round's uid |
| `per_mark` | mark → verified / not + the trace anchor |
| `net_moves` | the clue changes the verdict made (→ the clue uids) |
| `member_transitions` | the pool discard / replace / create (→ the member uids) |
| `gate` | the canary + the convergence |
| `note` | the director's summary |

#### The loop report

| column | what it is |
|---|---|
| `uid` | the loop report's UID |
| `parent_uid` | the loop's uid |
| `canary` | the canary result |
| `convergence` | the DIFF-quiet state |
| `coverage` | the faces + the task shapes |

#### The candidate set

The terminal node — the full verified set after all loops.

| column | what it is |
|---|---|
| `uid` | the candidate set's UID |
| `parent_uid` | the enclosing node (the terminal node) |
| `parts` | the verified parts forming the set (→ the report uids) |

#### The clue (the net)

| column | what it is |
|---|---|
| `uid` | the clue's UID |
| `parent_uid` | the enclosing node |
| `pattern` | the regex, verbatim |
| `literal` | literal / wildcard |
| `tier` | core / broad / wild |
| `source` | the incident uid / the BD code / the sniff report uid |

The trashcan is a stale mark on the registry (kept, never deleted) — not a column here.

#### The pool member (the mandate)


| column | what it is |
|---|---|
| `uid` | the member's UID |
| `parent_uid` | the enclosing node |
| `hypothesis` | the mandate text |
| `created_by` | the uid of the verdict that created it |
| `driving_evidence` | the report uids that created / discarded / replaced it |


#### The instance-bound inputs


| column | what it is |
|---|---|
| `uid` | the input's UID |
| `parent_uid` | the enclosing node |
| `name` | canary / doubt-pattern |
| `value` | the verbatim user-provided value |


#### The closure table (the backtrace)

The materialized transitive closure over the pointer edge table.

| column | what it is |
|---|---|
| `ancestor` | the UID |
| `descendant` | the reachable UID |
| `depth` | the edge distance |

### Incidents

The incident slice — the structured state of the INCIDENTS domain (the capture and analysis acts; the corruption face's
proof). The lead is the report (it carries the UID); the analysis references it. The slice exercises the whole-system
stale/pointer graph above (the decision registry + the pointer edge table); it states only the incident's instantiation.

#### The report (the lead; the UID)

The captured record — the re-constructable evidence; it is kept, never deleted. The report is a node in the decision
registry (its stale mark lives there); its content is the re-constructable evidence, so the analysis can run again.

- uid — the incident UID (the node; the essential coupler).
- the what-happened — the narrative (the irreducible prose of the evidence).
- the suspicion — the capture's provisional face read; a set of face codes (the TERMS face set; open, set-valued); the
  input to the analysis's re-reasoning.
- the anchor — (session, seq, tool): the anchor edit event; the join key into the trace DB (the load's ptr).
- the reconstruction — the date / branch + hashes / trace DB location / host.
- the proof — the byte-capture (the before/after refs), or not-recoverable.
- status — pending / confirmed / rejected (the current value).

#### The analysis (the conclusion)

The resolution of a pending incident — the stalable half; fully structured, no prose field.

- uid — its own node (references the report's uid).
- the face_set — the proven face set; a set of face codes (the load's face key space); re-reasoned from the report
  (incl. the suspicion) + the trace DB; may diverge from the suspicion.
- the attribution — the BD codes (the mechanism; the load's bd key space).
- the verdict — incident / not-an-incident.
- the proof — the re-verified byte-capture refs, or not-recoverable.
- the stale flag — active (false) / superseded (true); a report holds at most one active analysis (an invariant on the
  registry).

#### The analysis_prose (the reasoning snapshot)

The reasoning snapshot of one analysis, captured at the commit — the instant the prose leaves REASONING. A move, not a
copy: at any instant the prose is in exactly one place (in-flight → REASONING; committed → here); it is written once,
then frozen — the chain-of-custody of the reasoning act. Not a node: content under its analysis (inherits liveness).

- analysis_uid — the analysis whose snapshot this is.
- the text — the in-flight re-reasoning, frozen (the for/against, the mechanism, the lessons).

#### The hinges

Where the incident slice couples to the whole:

- the node registration — report.uid / analysis.uid → the decision registry (the UID is the node).
- the control hinge — REASONING's in-flight UID set ↔ the registry's stale flag (REASONING is the ephemeral control
  point; deleting a UID is the step-back trigger).
- the interdependency map — the pointer edges (the cross-domain reach).
- the part-of — analysis.uid → report.uid.
- the cross-store anchor — report.(session, seq, tool) → the trace DB (the load's ptr); pulls the realization.
- the cross-domain codes — analysis.attribution (BD) → BUG/TAXONOMY; analysis.face_set → the TERMS face set / the
  load's face.

The four fields EXTRACTION queries per confirmed incident (the genesis net's ground truth): status (the filter); the
anchor (the load's ptr); the attribution (the load's bd); the face_set (the load's face, corruption).

