# Extraction (the scout)

Natural-language mandates in, validated signal parts out. The clue set (the net) is the pre-filter. Corpus-, model-, and
language-bound — discarded once the load is robust: only when it is accurate enough does a query over the trace table
return clean examples.

## The task

Cast the WIDEST net that catches as many genuine byte-contract candidates as possible; then evaluate their truth to
build a SANE data population. The candidate population is rationalized by BEST EFFORT — the net is the miner's
retrieval, and every round also sniffs the current candidates for NEW clues: the unknown cannot be known.

The roles:

- **SCOUT** — sensor: MANDATE in, REPORT out (part-scope, N-tagged).
- **MINER** — mechanism: CLUE set in, CANDIDATE BODY + DIFF out. The candidate body is the scout's terrain; refining the
  clues is how I steer the next scout.
- **The DECISION** (clue edit, mandate) is mine, on the report + miner state + fresh diff.
- The focused scouts ride inside the focus rounds (R4–10): the strongest-signal clues, clue-neighborhood first, whole
  part only on ambiguity.

## Directives

- Ponder the paradox before EVERY turn: the WHOLE data population may hold many hidden patterns; fixating on ONE is an
  error, and is dangerous.
- The per-part test is content-only: what the part says, NOT where it came from.
- DATA DOMAIN (this phase): session id is the only metadata in the data population; cost allocation is a later phase.
  The data population is the durable artifact; the scouts are TRANSIENT — their logic is the durable record, their
  reports are the path to the data population, NOT the data population.
- This file states each fact once, affirmatively, as current truth. A false statement is replaced, the superseded form
  deleted, NOT annotated. Its force is its consistency, NOT any label.
- The scout's dispatch prompt is the only prompt authored in this loop; it is new per round.
- The miner computes the match. The scout decides signal or noise, by context.
- The noise label: the scout records it; its reading is the director's, at evaluation.
- error / corruption / clean — per PRODUCTION (the face axis). In the scout's field, error and corruption are faces of
  a realized signal: the scout marks the face by context; the director verifies it against the trace DB.
- Terms are hypotheses: iterate them to true or dismiss them; weight follows the iteration.

## The loop

Director-owned and self-improving: each round refines the clue set to reduce false positives in the candidate body; the
OPTIMAL DATA POPULATION is determined after the loop. Per round, in order:

1. evaluate the report;
2. move the net (clue changes, whole-checked), then re-mine — skipped while the mine stands (R1–R3);
3. create the mandate;
4. launch the scout.

The decision rides on the SUM of the channel — one expedition is a part. Scout effort (sample size / tokens) SHOULD
scale with the expedition's consequence — a bigger sample raises the report's accuracy probability. 

### Loop validation

After a loop is completed, or reaches the initial R4, the director should make an evalutative audit of the results, and 
give it to the user for consideration. Metrics for evaluation should include:
- **Canary:** one, or some scout reports should surface a clue(s) that was NOT given in the genesis clue set. This MUST be
  given by the user, eg. qwen-3.8 will say "my mistake", and this is a user observed clue withen a bug surface.
  The user MUST be asked for the canary(s) BEFORE the loop starts.
loop is a report problem, not a natural corpus absence.
- **Convergence: the DIFF goes quiet; a wildcard still matching on un-promoted parts = the signal for more rounds.

The loop's state — cursor, tallies, outcomes — derives from the database (the state of its tables). data.sqlite is born
at genesis (schema only).

## The round sequence

Establish first; the evidence then shapes the POOL (### Scout method). R1–R3 stand on the sequence; the POOL is re-
evaluated at the gate (after R3) and rewritten in this file before R4 draws.

### R1 Triage

The one round scoped on the whole (safe: the classes are disjoint and evidence-defined; cross-contamination has nowhere
to go). Mandate: evaluate the given genesis-mined parts; classify each, in this operational order:

1. **error** — the known harness contract string in the next edit event; the oldString/newString match corroborates.
2. **corruption** — what remains after error; the doubt pattern (the "hmm" family) is the entry, the byte reasoning that
   results is the proof — confusion, reasoning over bytes, a write landing without an error.
3. **noise** — the remainder; each report row carries the scout's label.

In R1 the mine stands as-is — the triage round judges faces; the net's rounds are the narrowing rounds. Field: a
stratified sample of the whole mine (--per-group) + context (--context) — the scout must see the outcome.

### Verification (the director, after R1)

Per marked row against the trace DB: did the error actually occur (the event carries the contract string)? Did the
corruption actually occur (a successful edit + byte divergence — retry, unexpected read-back, shell escape)? verify.py
accepts the verified rows into instances; the round's summary rides in a director note.

It produces:

- proof of the foundational mechanism (both faces real, at measurable rate);
- the load's first rows (the load is populated from R1 and grows every round);
- the transform's face-derivation rehearsed by hand on real parts;
- the first evidence for the gate.

Rates are window-scope (N-tagged); the verified instances are whole-scope facts.

### R2 / R3 Context

What surrounds the verified rows: simple direct edit, complex multi-step task, or a pattern not yet considered. R2 = the
error set; R3 = the corruption set. Field = the verified set (--instances) + the trace. Output = POOL material.

### Gate (after R3)

Discard / replace / create on the report evidence; the POOL is rewritten in this file before R4 draws.

### R4–10 Focus + narrow

The POOL's mandates, one per round; the clue pool narrows on the standing logic (wildcard promotion, trashcan, whole-
checks); the focused scouts ride inside.

### Sniff

Constant, rounds 1–10: every report carries the new clues and new patterns found in scope; an empty list is itself a
finding.

### Stop

After scout 10: I evaluate everything (coverage of what the reproduction needs — faces and task shapes; the net's diff;
the POOL's diff) and report to the user; the user and I decide together whether more scouts go, and how many.

## Scout method

The mechanics of one round.

### Mandate

One hypothesis from the POOL, per expedition. The scout's marks stay content-only; the mandate scopes the scout's
reasoning — the judgment over the sample, the pattern read, the glimpses feeding the net and the POOL — and its breadth
sets the report's clarity: the judgment attaches to one causal shape. The census shape is the exception (R1), and it is
safe where the classes are disjoint and evidence-defined.

### The pool

The director's division of the WHOLE, held in this file. The division is made as a consideration of what comes after the
scout — the categories that will align to the load's columns, the reproduction materials. At genesis it is an
HYPOTHESIS: the director's best inference from the task, the harness (opencode), and the bug (BUG).

It is fluid: per report, the director

- **discards** — disproven (a new one is created);
- **replaces** — a newly gleaned hypothesis beats a remaining one (a swap);
- **creates** — gleaned: a noise label that names the shape the part belongs to is a mandate in seed form; or from task
  / harness / bug.

Each round's mandate is the director's choice: R1–R3 from the sequence, R4–10 from the POOL's current state.

Examples of the director's seed mandate — what the POOL looks like at genesis (its current state before R1):

- "a direct user instruction leads directly to an error" — a simple edit request → a no-match error within the next turn
- "an indirect user instruction led to a complex agent task set which led to an error"
- "an editing task resulted in corruption" — a successful edit, no error face
- "agentic hesitation around the byte mechanics — the 'hmm' family — where the bug's pattern is occurring in the part's
  own reasoning"
- "the retry path: after a no-match, the reasoning re-quotes the read render instead of re-reading the file — the
  failure compounds across retries"
- "the user workflow patterns that lead into the bug — the session's task shape (one-line edit / multi-file refactor /
  parallel agents)"
- "recovery after an error: the shell-escape trajectory over the bytes (cat -A / sed / hexdump)"

The bounded list corrupts the data population — the trap to avoid: invention stops (the division stays pre-knowledge;
the whole's hidden patterns — the paradox — stay outside it forever); disproven hypotheses contaminate later fields; the
loop degenerates from hypothesis-refinement to list-execution; the stop rule breaks (list-empty ≠ whole-covered). End
state: the load is a table of genesis hypotheses, not of the corpus.

### Wildcard promotion

- A wildcard (generic) clue is a seed. The scout finds specific instances; each is promoted to its own literal clue
  ("exactly N" → "exactly one").
- A round with no new wildcard matches outside already-promoted literals: the likelihood has dropped — move the
  wildcard to the trashcan; the next scout works a tighter net.
- The scout reports findings; I decide on the report after each excursion.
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

- Field files are self-contained: the scout's brief points at nothing outside the two field files. The mech file's
  section [0] is the full clue inventory (names, tiers, verbatim patterns).
- Parts are keyed [n]; the [n]→ptr hinge (the fieldkey table) is director-side — the field carries keys, content, and
  stats; the loader hinges to ptr on load.
- The mech sections are generated by field.py; the scout reads them as given.
- The report is written section by section (finish a section → append → next): a block above the runner's per-step
  output cap truncates, compacts, and restarts.
- Fidelity first: the scout's reasoning stays; fixes are structural, never finding-hints.

### Epistemics

- A scout sample (N parts) generates a hypothesis.
- The discipline runs at two levels, both mine: the net (a clue change only after a whole-check — the DB is the whole;
  a regex over all matching parts costs seconds) and the division (a mandate earns its standing by its own expedition;
  the POOL is evaluated on report evidence).
- Reading is reserved for context-dependent judgment — my verification and the context rounds.
- Every interim number carries its N tag. A number taken over presented windows is window-scope: it speaks to that
  window; the whole-check speaks to the whole.

### Mine boundary

- A probe at the last mine's boundary separates pre-mine misses (real net gaps) from post-mine misses (the next mine
  absorbs them).
- Recompute the boundary after each mine.

### Expected drift

- The process adds rows to the trace DB between mines; the re-mine's count is higher — the re-mine absorbs the delta.
- Censuses compare to mine.out, not to a remembered number.

