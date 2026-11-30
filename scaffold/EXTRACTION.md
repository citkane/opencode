# Extraction (the scout)

Natural-language mandates in, validated signal parts out. The clue set (the net) is the pre-filter. Corpus-, model-, and
language-bound — discarded once the data population is robust: only when it is accurate enough does a query over the trace table
return clean examples.

## The task

Cast the WIDEST net that catches as many genuine byte-contract candidates as possible; then evaluate their truth to
build a SANE data population. The candidate population is rationalized by BEST EFFORT — the net is the miner's
retrieval, and every round also sniffs the current candidates for NEW clues: the unknown cannot be known.

The roles:

- **SCOUT**: receives a MANDATE and REPORTS on it (part-scope, N-tagged).
- **MINER**: a mechanism - a CLUE set goes in and a CANDIDATE BODY + DIFF comes out. The candidate body is the scout's
  terrain; refining the clues is how the agent steers the next scout.
- **DIRECTOR** (the agent): owns the loop — the net, the mandates, the evaluations (The loop).

## Director directives

- Ponder the paradox before EVERY turn: the WHOLE data population may hold many hidden patterns; fixating on ONE is an
  error, and is dangerous.
- The data population is the durable artifact; the scouts are TRANSIENT — their logic is the durable record, their
  reports are the path to the data population.
- The scout's dispatch prompt is new per round, shaped by the sum of gained reports.
- The miner computes the match. The scout decides signal or noise, by context.
- The noise label: the scout records it and its reading is for the director at evaluation.
- error / confusion faces in the scout's field are hypotheses: the scout marks the face by context; the director
  verifies against the trace DB and the trace evidences it.

## The loop

Director-owned and self-improving: each round refines the clue set to reduce false positives in the candidate body; the
OPTIMAL DATA POPULATION is determined after the loop. Per round, in order:

1. evaluate the report;
2. move the net (clue changes, whole-checked), then re-mine — skipped while the mine stands (R1–R3);
3. create the mandate;
4. launch the scout.

The decision rides on the SUM of the channel — one expedition is a part. Scout effort (field size / tokens) SHOULD scale
with the expedition's consequence — a bigger field raises the report's accuracy probability.

### Loop validation

After a loop is completed, or reaches the initial R4, the director should make an evaluative audit of the results, and
give it to the user for consideration. Metrics for evaluation should include:
- **Canary:** one, or some scout reports should surface a clue(s) that was NOT given in the genesis clue set. This MUST
  be given by the user, eg. qwen-3.8 will say "my mistake", and this is a user observed clue within a bug surface. The
  user MUST be asked for the canary(s) BEFORE the loop starts; a missing canary is a report problem, not a natural
  corpus absence.
- **Convergence:** the DIFF goes quiet; a wildcard still matching on un-promoted parts = the signal for more rounds.

The loop's state derives from the database (the state of its tables). data.sqlite is born at genesis (schema only).

## REASONING

The process's fluid state lives in the REASONING file — co-located with this file, untracked by git, re-derivable. The
database is the ground truth for the structured half. The file is the ephemeral control point — it holds only what is in
flight: the in-flight UIDs, the re-reasoning over them, and the pointers; steady-state, the file is empty. Bootstrap: if
the file is absent, create it from the form templates below. The step-back: delete a UID from the file (the in-flight
set) — the node is flagged stale (the registry), its shadow is flagged (the closure), the dependent prose is deleted
in every domain, and the act is re-derived from the re-constructable facts (DATA: the whole-system mechanism).

Each section is one in-flight node (the set is open): the in-flight loop, the in-flight round within it, and — at the
boundary — the candidate set. Within a round's section the three acts are content — the mandate (the member chosen, the
field, the prompt set), the report (the reading of the scout's report), the decision (the verdicts, the net moves, the
member transitions, the gate). The prose points at the facts it rests on — the pointers are first-class and extractable,
not free text. The schema in DATA is the shared fixed point. At the commit the facts are written (the registry + the
edges), the in-flight prose is frozen (the snapshot, the chain of custody), and the section clears. The scout's own
reasoning is trace data at the report's anchor, not in this file.

### The scout prompt set

Re-derived as a whole set each round, in context of the new facts — never one prompt at a time; the set is the mandate's
content, in-flight under the round's UID, discarded at the commit. Prose: the per-prompt rationale. Reads: the pool's
members, the prior round's report, the net's state (the diff), the verified instances (the context rounds), the
instance-bound inputs. Writes: none — the set is derived. Pointers: each prompt points at the pool members and the
report evidence it rests on.

### The pool (the mandates)

The live membership is data (DATA: member / standing / driving evidence); the pool-reasoning is prose. Prose: why this
hypothesis stands, what the evidence drove. Reads: the report, the net's state; at genesis, BUG / TAXONOMY. Writes: the
pool's membership — discard / replace / create. Pointers: each member's driving evidence points at the report uids; the
prose points at the members.

### Verification

The verdicts are data (instances; the director notes in the report); the adjudication is prose. Prose: per marked row,
did the error / confusion actually occur, and its judgment. Reads: the marked report rows, the trace DB (the events, the
churn). Writes: the verified rows (instances), the round's summary (the director note). Pointers: each verdict points at
the report row and the trace evidence observed.

### Gate / loop validation

The metrics are data (the census, the diff, the pool's state, the instances); the evaluation is prose. Prose: the
coverage (faces and task shapes), the canary, the convergence — and the gate's discard / replace / create. Reads: the
census + diff, the pool, the report, the instances, the instance-bound inputs (the canary). Writes: the pool's
membership (the gate's discard / replace / create). Pointers: the evaluation points at the metrics and the pool's
state.

## The round sequence

Establish first; the evidence then shapes the POOL (Scout method). R1–R3 stand on the sequence; the POOL is re-evaluated
at the gate (after R3) and rewritten before R4 draws.

### R1 Triage

The one round scoped on the whole (safe: the classes are disjoint and evidence-defined; cross-contamination has nowhere
to go). Mandate: evaluate the given genesis-mined parts; classify each, in this operational order:

1. **error** — the known harness contract string in the next edit event; the oldString/newString match corroborates.
2. **confusion** — the doubt pattern (the "hmm" family) is the entry; the churn — reasoning over bytes, retry, shell
   escape — is the proof.
3. **noise** — the remainder; each report row carries the scout's label.

In R1 the mine stands as-is — the triage round judges the two faces; the net's rounds are the narrowing rounds. Field: a
stratified draw of the whole mine (--per-group) + context (--context) — the scout must see the outcome.

### Verification (the director, after R1)

Per marked row against the trace DB: did the error actually occur (the event carries the contract string)? did the
confusion actually occur (the churn — retry, shell escape)? verify.py accepts the verified rows into instances; the
round's summary rides in a director note.

It produces:

- proof of the foundational mechanism (the two faces real, at measurable rate);
- the candidate populations's first possible rows (the candidates are populated from R1 and grow every round);
- the transform's face-derivation rehearsed by hand on real parts;
- the first evidence for the gate.

Rates are window-scope (N-tagged); the verified instances are whole-scope facts.

### R2 / R3 Context

What surrounds the verified rows: simple direct edit, complex multi-step task, or a pattern not yet considered. R2 = the
error set; R3 = the confusion set. Field = the verified set (--instances) + the trace. Output = POOL material.

### Gate (after R3)

Discard / replace / create on the report evidence; the POOL is rewritten before R4 draws.

### R4–10 Focus + narrow

The POOL's mandates, one per round; the net narrows on the standing logic (wildcard promotion, trashcan, whole-checks).

### Sniff

Constant, rounds 1–10: every report carries the new clues and new patterns found in scope; an empty list is itself a
finding.

### Stop

After scout 10: the agent evaluates everything (coverage of what the reproduction needs — faces and task shapes; the
net's diff; the POOL's diff) and reports to the user; the user and the agent decide together: if another loop is
started, and how many scouts it will dispatch.

## Scout method

The mechanics of one round.

### Mandate

One hypothesis from the POOL, per expedition. The scout's marks stay content-only; the mandate scopes the scout's
reasoning — the judgment over the field, the pattern read, the glimpses feeding the net and the POOL — and its breadth
sets the report's clarity: the judgment attaches to one causal shape. The census shape is the exception (R1), and it is
safe where the classes are disjoint and evidence-defined.

### The pool

The director's POOL — the division of the WHOLE. The pool is made as a consideration of what comes after the scout —
the categories that will align to the load stage's columns, the reproduction materials. At genesis it is an HYPOTHESIS: the
director's best inference from the task, the harness (opencode), and the bug (BUG).

It is fluid: per report, the director

- **discards** — disproven (a new one is created);
- **replaces** — a newly gleaned hypothesis beats a remaining one (a swap);
- **creates** — gleaned: a noise label that names the shape the part belongs to is a mandate in seed form; or from task
  / harness / bug.

Each round's mandate is the director's choice: R1–R3 from the sequence, R4–10 from the POOL's current state.

Examples of the director's seed mandate — what the POOL looks like at genesis (its current state before R1):

- "a direct user instruction leads directly to an error" — a simple edit request → a no-match error within the next turn
- "an indirect user instruction led to a complex agent task set which led to an error"
- "an editing task resulted in confusion" — a successful edit, no error face
- "agentic hesitation around the byte mechanics — the 'hmm' family — where the bug's pattern is occurring in the part's
  own reasoning"
- "the retry path: after a no-match, the reasoning re-quotes the read render instead of re-reading the file — the
  failure compounds across retries"
- "the user workflow patterns that lead into the bug — the session's task shape (one-line edit / multi-file refactor /
  parallel agents)"
- "recovery after an error: the shell-escape trajectory over the bytes (cat -A / sed / hexdump)"

A bounded list poisons the data population — a trap to avoid. Mandates must be continually re-invented from new report data. 

### Wildcard promotion

- A wildcard (generic) clue is a seed. The scout finds specific instances; each is promoted to its own literal clue
  ("exactly N" → "exactly one").
- A round with no new wildcard matches outside already-promoted literals: the likelihood has dropped — move the wildcard
  to the trashcan; the next scout works a tighter net.
- The scout reports findings; the agent decides on the report after each expedition.
- Disambiguation is post-loop analysis.

### Dispatch form

The dispatch is assembled in order:

1. The mandate — first, stated positively.
2. The report format — declares the round's vocabulary (which cls values it uses) and the noise-label requirement.
3. The BEWARE line, in these words: "BEWARE — when you are making an evaluation on the context of the match, the part
   MAY ALSO include the match because it is ALSO the subject of discussion (meta)."
4. One boundary line: the report's content spec is the boundary — instances and evidence (quotes, counts, N tags); the
   report is the scout's complete output (the stopping condition). A subagent has no concept of an external decider;
   naming one frames the very decision it is to withhold — the content spec alone draws the line.

- The full report is loaded into the channel (per scout_id); the TUI returns only a compact handoff — N, one-line
  summary per section, flag any anomaly. The full text is never generated twice.
- Field files carry part keys + content + clue stats (+ the context sections when context is on) — all given; the scout
  reads them as given.

### Field form

- Field files are self-contained: the scout's dispatch points at nothing outside the two field files. The mech file's
  section [0] is the full clue inventory (names, tiers, verbatim patterns).
- Parts are keyed [n]; the [n]→ptr hinge (the fieldkey table) is director-side — the field carries keys, content, and
  stats; the loader hinges to ptr on load.
- The mech sections are generated by field.py; the scout reads them as given.
- The report is written section by section (finish a section → append → next): a block above the per-step output cap
  truncates, compacts, and restarts.
- Fidelity first: the scout's reasoning stays; fixes are structural, never finding-hints.

### Epistemics

- A field (N parts) generates a hypothesis.
- The discipline runs at two levels, both the agent's: the net (a clue change only after a whole-check — the DB is the
  whole; a regex over all matching parts costs seconds) and the pool (a mandate earns its standing by its own
  expedition; the POOL is evaluated on report evidence).
- Reading is reserved for context-dependent judgment — the agent's verification and the context rounds.
- Every interim number carries its N tag. A number taken over presented windows is window-scope: it speaks to that
  window; the whole-check speaks to the whole.

### Mine boundary

- A probe at the last mine's boundary separates pre-mine misses (real net gaps) from post-mine misses (the next mine
  absorbs them).
- Recompute the boundary after each mine.

### Expected drift

- The process adds rows to the trace DB between mines; the re-mine's count is higher — the re-mine absorbs the delta.
- Censuses compare to mine.out, not to a remembered number.

