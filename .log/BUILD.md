# BUILD — the build record (the pr-reporting scope)

## The log - Use the `dogfood-closeout-classification` skill to record process state in this section.

## The meta-framing

The design (the WHOLE) owns and subsumes the plans. It is the governing constraint.

The implementation is a multi-turn process that does NOT have to be consistent at the unit/group level at each step.

The plans are PARTS of the whole design. A single plan implementation may remain internally inconsistent until the
WHOLE is resolved. Consistency convergence is the end goal.

"stage N leaves X inconsistent; stage M resolves it" is held in context as a meta-fact, and logged to BUILD at 
evaluatative intervals as defined by protocol (AGENTS).

### The process architecture

The build is contract-first. Before code, the HOW is resolved by writing the contract — the domain's endpoints,
their form, and the input/output shapes — into DATA. DATA is the single home of the contract; the code and the
tests both fulfil it.

The domain is a DDD structure of two parts. The units are the trivial, composable parts — small, one thing, pure,
no side effects. The compositions are the contractual endpoints that assemble them — the API, realized in the
package's `__init__.py` at its highest level, and decomposed in a sane fashion down the domain hierarchy. The Law of 
Demeter holds at the seam, the units carry the pure logic.

A functional test is concerned only with the contract made executable at the outer boundary: input in, expected
output out. It tests the composition, it does not build it — the inner seams belong to the unit tests.

The principle: do the expensive reasoning — the composition and its contract — before writing the code that may need
to be re-implemented as the build evolves. The units SHOULD be simple and do only one thing, so they may written
directly at implementation.

This is the working model; the implementation may be refined at a logical step-back point, when the WHOLE is clearer.
Reference: [NHSBSA Digital Playbook — Clean code](https://nhsbsa.github.io/nhsbsa-digital-playbook/development/coding-clean-code/)

### **Bearing, not for loading:**
the top-level coordination lives in the user directory `~/.opencode/plan/opencode/edit-contract/` 
`PLAN.md` (the coordinator) and `BUILD.md` (this document's predecessor: the PR-work record). In case they are needed.
References to the user directory space belong in this exact location exclusively.

## The brief
Create the mechanism that serves one purpose - to reliably reproduce the bug in all its faces.
The deliverable will be a set of documents/prompts that can be consumed independantly by any opencode session running
in the buggy binary environment, and a bug related incident will more then likely occur for a specific outcome that
can be traced back to a source code root cause.

The vehicle for this is a ETL pipeline that produces a data population that can be acted on by a production process
that will hunt for the optimal document/prompt combinations. The bug passes through a model in a complex functional
chain, so the point we are trying to re-create is not linear - it is chaotic and noisy - so the strategy is to filter
the noise and identify the patterns needed for reproduction. The reproduction is thus more complex than fixing the bug
in code, which is already done. The reproduction is the proof of the fix.

## The build process
The design, and the plan parts as presented below are a complex WHOLE.
Ponder the fallacy:

There is no right or wrong order of implementation. Each part simultaneously provides to the others, but is also
informed by the resolution of the other. Consistency can thus only be achieved at the end of the implememtation
process by auditing the whole. Each turn is thus a movement towards the end consistency, but inconsistency must
be expected. Each turn may be a part evolution over many domains, and work done may be temporary - unresolved or
intended to be migrated/dissolved at a later stage. This is all reasoned evolution - not sloppy mistakes.

Meta state reasoning is kept in context memory - NEVER written to the files. It MAY be written to this BUILD
file as a log - a memory to be kept over compaction / session boundaries. AGENTS defines the protocol.

The plans below provide a rough structure as a scope. Each presented stage should be considered as ~1-3 turn stops,
and each stop is a point where the user may evaluate and steer the process.

## The design

The design is an open method - a open set: the data is composed of forms; eg. a hypothesis, proof, the scout prompt set, a
prompt, a report, reasoning over a report — and whatever else may emerge. Many layers with boundary disciplines:

- Logic: the domain documents: tracked, immutable; the what and the why. Any code/data re-derivation must fit the logic.
  Logic is written in the architectural dialect.

- Skills (opencode harness definition) are the bridge to code implementation. Logic documents load the skill and use
  it to effect the process. Skills are written in the engineering dialect.

- Code is the mechanical implementation for all tasks that do not involve reasoning. It is written using DDD and clean
  code principles, and names are derived from TERMS or the logic contexts.

- REASONING is a fluid state document: one instance per domain, co-located with the domain's logic doc; untracked by git
  and re-derivable through the proccessing of data. It is a ephemeral control point for its domain: it holds only what
  is in flight and is created at genesis. The prose that it contains is linked to the data UID of the unit/group that it
  derives from, so deleting the prose will result in the purge of the chain of of connected decisions from the database
  and other REASONING files. At this point of deletion, the deleted prose is copied to database as a frozen audit artifact,
  and it and all of its descendants are flagged as stale. Any future data derivations are thus fresh and true, based
  only on trustworthy data driven conclusions.

- Database — data.sqlite: gitignored; schema-only at genesis; the mutable structured state; ground truth for
  the data driven decisions. The schema is a DAG forest. DATA connects data across all domains by the schema. 

- The hard data-flow fact: the opencode DB trace holds error + confusion, not file bytes — so it carries only two
  trace-observable faces. corruption, a third face, is the INCIDENTS analysis verdict, proven in that domain only by the
  file's before/after byte-capture.

- Logic documents are written in the architectural (metaphoric) domain dialects, and then narrowed towards the engineering
  dialect in associated skill files that bridge to code implementation/database queries. TERMS is the link between the
  dialects.

### The relationship every data form instantiates 
REASONING ↔ data - A form MAY use both, or a part. This is pre-determined by design in the logic documents: a per-form 
template describes how it is presented in REASONING, or the schema defines it. DATA is the shared fixed point — the 
structured contract across all forms; DATA holds the complete system schema, human-readable, using ("[table] — [purpose]" +
columns) in MD table form. Template + schema = the complete spec of how a form uses REASONING + data.

### Instance-bound inputs 
Logic is instance-independent; anything bound to this instance (this model, this opencode DB, this corpus) is state.
The process ("ask the user for X, store it, use it") is logic; the value of X (eg. the canary, the "hmm" doubt-marker)
is state — acquired at runtime from the user into the DB.

### Re-derivability is the safety property
The REASONING prose knows where its supporting facts are (the pointers are first-class data).
Discard the prose → the facts it carried are marked STALE, not deleted (stale data is the footprint of the
previous reasoning; valuable meta-information for re-architecting). A step-back is then: discard prose → mark the facts
stale → follow the child edges, traversing to the descendant closure (node → descendant → leaf) → the affected whole is
audited → re-reason fresh over the (rebuilt) DB. This replaces hunt-and-hand-clean with discard-and-re-derive.

### Lifecycle split
Facts are marked (stale) and kept — never hand-deleted; derived values (eg. projections, the prompt set) are regenerated
from the current facts + logic; prose is re-reasoned — at the commit the in-flight prose is frozen (the snapshot, the 
chain of custody; kept, never re-asserted — a stale conclusion re-stated as if re-derived is an inconsistency trap).

### Bootstrap
At genesis, if a domain's REASONING file is absent, the domain's logic doc carries the instruction: create it
from the template. Template tracked, instance untracked. At genesis the fluid state is created fresh — nothing "moves"
(there is no prior state; the stale machinery is for later step-backs).

### The whole-system stale/pointer graph

The re-derivation safety property, whole-system: the reasoning↔decision dependency is explicit data, so a
step-back's affected whole is computed by traversal, not recollected. Every domain exercises it; the full census of the decision
items is this convergence stage.

- the decision registry (the node table) — the union of every domain's decision items; every structured decision item
  is a row. Columns: `uid` (the node; the essential coupler — one global sequence) · `domain` · `section` ·
  `stale` (active / stale; stale is kept, never deleted — the footprint of the previous reasoning) · `created` ·
  `superseded_by`. The stale flag lives here, one place; a domain read joins to it (`stale = false`); "flag all
  descendants from any UID" is one traversal landing in one column.
- the pointer edge table (the derivation DAG) — one row per direct parent → child edge (the child is built on the
  parent); reachability is derived by query, never stored. Columns: `parent_uid` · `relation` (part-of / depends-on /
  derived-from) · `child_uid` / `child_symbol` + `symbol_kind` (the leaf ref: uid / BD code / face code / anchor).
  Stale propagates parent → child; a step-back flags a node and its descendants, never its ancestors.
- the stale rule — the commit writes the active item (`stale = false`); the superseded item is kept `stale = true`
  (write active, keep the prior, never delete).
- the read — scoped to `stale = false`; the stale items are absent from the read set (kept, user-eyes-only).
- the traversal — a step-back flags the node and its descendants (follow the child edges to the leaves); the affected
  whole is that descendant set.
- the step-back — delete a decision UID from REASONING (the ephemeral control point) → the node and its descendants
  are flagged stale (the DB) → the descendant REASONING prose in every domain is deleted.

## The plan (the EXTRACTION implementation, staged)

Governing statement: EXTRACTION must be based on all faces, but the opencode DB can only provide for observation of error 
and confusion — corruption is found in file byte comparison, which is not stored there. The corruption face is provided by
INCIDENTS, and must be provided to EXTRACTION in a compatible data structure so that the pipeline may start with a 
full face set.

### Stage 1 — the EXTRACTION logic

The fluid state is created fresh at process start (the bootstrap). At genesis there is no prior state.

The genesis requires a seed clue-set for the miner. This set is derived from:
- The known opencode error strings
- Solid clues that can be derived from the INCIDENTS data (these incidents are proven fact)
- Known patterns that the user has observed from their experience with specific model(s) whose reasoning/logs forms the
  corpus of the opencode DB, e.g the "hmm" doubt pattern. This provides a broad wildcard clue pattern(s).
- Any other wildcard patterns that can positively (with high probability) be derived from the INCIDENTS data.

Roles:
- The miner - a mechanical instrument that extracts clue based sample sets from the opencode/INCIDENTS DB for the scouts
  to explore.
- The director - the agent that manages reasoned decision making, e.g. the clue set evolution, the scout 
  mandates/prompts/reports, the loop convergence status. It is the process controller, and interacts with the user in
  this respect.
- The scout - A subagent that evaluates a mandate/prompt in context of the given sample set, and reports on findings.
  Each scout also looks at the surrounding context of the samples, and reports on patterns / clues that may not have 
  been discovered yet.

A round is a set process:
create/update clue set -> upate miner -> mine samples -> create mandate/prompt -> dispatch scout -> evaluate report

The loop feeds the preceeding round into the next, a self-improving cycle:
Part mechanical, part reasoned. The purpose of any given loop is to narrow the clue set (not necesarrily its size)
so that wildcards no longer contribute to the sample shape, and to increase the candidate data population set with 
high probability candidates. The end of a loop is evaluated in terms of convergence, and a decision is made with the
user on whether to create another loop, now many rounds it should contain, and what the mandate focus(s) should be.

The initial loop is fixed at x10 rounds, with the first N rounds have pre-determined mandate focusses:
- Associate the clues with the faces.
- One round per face - Expand the clue-set by proximity investigation

The product of EXTRACTION is a high quality data candidate population that can be fed into TRANSFORM.

### Stage 2 — the schemas (→ DATA; the system schema)

The logic (the rules) and the examples (the illustrations) stay in EXTRACTION as hard-coded information. The database
stores, non exhaustively, items such as:

- Instance-bound inputs — e.g. the canary + the "hmm" doubt-marker (acquired from the user at loop start; referenced by the
  net / query). The instance-bound inputs need a cross-cutting home, queryable by other actors in the process.
- The process results, eg. the scout reports (each data point migrates through the ETL process, and must be designed
  to optimally inform the LOAD as it evolves through the pipeline)
- The process reasoned results, eg. the mandates, the post-loop evaluations, etc. These can potentially go stale.
- The genesis derivations - eg. the genesis clue set - this can also potentially go stale.

### Stage 3 — the REASONING templates

The template shape: where the form's prose lives in REASONING; which data it reads/writes; how the prose points at that
data. This is implicitly (by structural design) designed to enable the stale mechanism. 

The schema in DATA is the shared fixed point. The form-set is open, e.g.;

- The scout prompt set (re-derived as a whole set per round, in context of the new facts. REASONING holds the why + the
  current set members, pointing at the UID that drove it). The superceded set is retained in the database so that it cannot
  pollute the derivation of the new set;
- The division / the mandates (formed from the logic + examples at process start, then create/supercede per report);
  The superceded is retained in REASONING to provide background context for derivation of the new.
- The verification: the verdicts are data, the adjudication prose is REASONING - presented in historic order so that the
  history may be reasoned over and inform the next decision. 
- The gate / loop-validation (canary, convergence; the metrics are data, the evaluation prose is REASONING). This feeds
  back into decisions about additional loops. 

## The plan (the INCIDENTS implementation, staged)

`.log/INCIDENTS.backup.md` is an artifact of a process evolution. It holds valuable in-process data of bug manifestations
that have occured while the build process has proceeded. The plan here is to establish a streamlined, database integrated
process, and then migrate the captured backup data into it. Because the corruption face can only be observed in this
domain, at byte level, it becomes the ETL pipline entry source for this face.

The migration must be high fidelity (no data loss), but some of the already analysed data in the backup is stale. It was
based on incorrect historical assumptions. The evidence is however sound. It can be re-analysed and new conclusions reached.
Migration should thus:
- key (by UID) each UID by report.
- Store old conclusions linked to the UID as stale
- create the new logic document and REASONING document to implement the new process.

The data capture / incident report hook is in AGENTS.
The new mechissm has its own domain under the `incidents` directory.
The backup file is used as the data store for any incidents live incidents that occur before migration is complete,
and the logic is based on the new INCIDENTS file, adapted for the old document based storage format in the backup.

### Stage 1 - the logic

The INCIDENT system as partly meta-process, structural data source and paradox. Because the agent exists and operates
within the harness that contains the bug - it is blind to the bug because the bug itself causes the harness to present
byte level lies as truth via its tools. The model is told to trust the tools, but the tool is buggy, and the INCIDENT
mechanism asks the model to detect and analyse this very bug with its buggy tools. The paradox is resolved by one
known fact - shell is the ONLY byte level tool that can be trusted. Evaluation is thus a product of what the model
believed was true, and what can be proven using the shell tool.

At the start of any turn that the agent will make an edit - a copy of the target file(s) must be stored in a git
untracked sub-directory. This byte record is part of the data-set, so the copy must be uniquely locateable and
associated with the incident UID.

At the end of any turn that an edit was made, agent should evaluate a number of factors, and decide if a bug related
incident occured. If YES, then a templated report must be written, with a prose summary. The summary gets written to
REASONING for later evaluation, and the report is written to the database. The report must contain all the facts 
required to re-construct the incident for analysis at a later time.

The incident mechanism must not materially hold up the workflow in which it exists, thus analysis is an independant
decision - which incidents to analyse when. The agent performing the analysis must come to the conclusion of whether
the incident was a manifestion of the bug, and derive all the relevant data points required to feed the downstream
ETL and production pipeline. The report gets stored in the database associated with the incident UID so that the stale
mechanism can invalidate the verdict while leaving the evidence intact. Stale verdict will thus move an incident back
to a pending status, ready to be re-evaluated.

Both the report and the investigation are represented in REASONING; a step-back flags a node and its descendants stale.

### Stage 2 — the schema

The INCIDENTS schema must accomodate at least two schema tables, the incident and the analysis. Linkages and hinges are
WHOLE scoped - INCIDENTS feeds into the ETL as a data source, and will also be consumed by production as a source
of proof and hypothesis fabrication.

Its schema should thus be designed wholisticaly to provide what the WHOLE will need, and to accomodate what the WHOLE
MAY need that is yet unknown. It must be integrated with the larger design so that the "stale" mechanism works reliably.

The schema must also ensure that data from the old mechanism can be migrated without loss.


### Stage 3 — REASONING template

REASONING should present at minimum:
- The incident prose
- The analysis prose and verdict, with UID for the "stale" trigger

### Stage 4 — the migration

Must be lossless.
All existing entries are reverted to pending, and existing analysed incident data is stored as stale. 

Complete when: 
- every entry's captured record is in the database (re-read against the backup; nothing dropped)
- every entry is pending and reflected in REASONING 
- the recorded conclusions are all marked as stale

## The plan (the TRANSFORM implementation)]
The director recieves the candidate data population, and makes reasoned decisions over each one.
This is a reasoning filter - is the candidate a real bug manifestation or not.

Once the candidates are filtered, the director will reason over the abstractions and categorisation that may
be required to inform the LOAD, and the results are passed forward.

Proof of the symptoms, and their TAXONOMY based vocubulary can be drived here, and form part of the LOAD, which
will take into account the mappings to trace back to the source code root causes. (also part of the "stale" mechanism)

If more vocabulary is discovered in the PRODUCTION process, it is passed back here for processing, and REASONING
is updated here.

## The plan (the LOAD implementation)

The LOAD creates the consumable data in its final form, and provides the data retrieval mechanism for PRODUCTION.
The schema for load MUST be optimally considered to satisfy the complex forms of data analysis that will be needed
by PRODUCTION.

This is where the fallacy is extremely pertinent - this is a yet unknown end point that is informed by an unbuilt
means, and the means requires knowledge of this end in order to be be optimally built. The build process must thus be
muti-stepped, multi-layered on NOT focussed on unit consistency, but rather on evolution towards consistency of the whole.

## The plan (the PRODUCTION implementation, staged)

This will be a heavily collaborative stage between agent and the user. DATA (from the LOAD) will be the source of truth to
test various hypotheses about what the optimal way to reproduce the bug could be.

Full knowledge of the mechanics of the bug is known from BUG - but the complexity is non-mechanical - the observation is
post-model being involved in a functional inter-relationship.

Hypotheses are thus generated, tested and evaluated as proven or not - each result informing the other. TRUE or FALSE, including
the reasoning are all valuable data, and must be recorded in REASONING with the established design logic.

Examples of hypotheses:
- strange `\n` type joins mid-words in oldString are buggy splits, and are most likely to cause an error in reflow work after a `-` hyphenated
  word.
- Complex reasoning over large blocks of varying indent code will cause the model to choose a bad oldString anchor, and trigger confusion. 

## The plan (the SKILLS and CODE)

Once the logic has found consistency, the code implementation must be considered. This will be two stages:

### SKILLS stage

Every domain will have an associated opencode skill file. The skill will be used as a bridge between logic and code.
Skill files will be written in favour od the engineering dialect - strongly technical, accurate and terse.

#### Post skill logic document simplification
After the skill is complete, the logic file may be relieved of redundant duties, and its prose simplified in favour of a call
to the skill. The logic remains complete - but the code call implicitly fills in the blanks by semantics and functionality.

Example:
DATA defines the schema and declares the endpoint contracts - the DATA skill holds the data source locations, and the sql queries / code calls / protocols required
for the data to flow.

### CODE stage
Supporting code is DDD by design, and written by clean code standards. It is located under the `/src` directory in a reasoned sub-folder structure.
All names, terms, comments are hinged on TERMS and the logic that the code supports.

The src directory has a README file that provides humans with a high level, simple to understand explanation of the code organising structure,
its purpose and its implementation strategy.

