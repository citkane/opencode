# Extraction (the scout)

[description]

## The task

[statement]

The roles:
[list]

## Director directives
[refine/improve/add]

- Ponder the paradox before EVERY turn: the WHOLE data population may hold many hidden patterns; fixating on ONE is an
  error, and is dangerous.
- LOAD's data population is the durable artifact; the scouts are TRANSIENT — their logic is the durable record, their
  reports are the path to the sample data population.
- The scout's dispatch prompt is re-derived per round, improved by the sum of gained reports.
- The miner computes the match. The scout decides signal or noise, by context.
- The noise label: the scout records it and its reading is for the director at evaluation.
- error / confusion faces in the scout's field are hypotheses: the scout marks the face by context; the director
  verifies against the trace DB and the trace evidences it.

## The loop

Director-owned and self-improving: each round refines the clue set to reduce false positives in the candidate body; the
OPTIMAL data candidate population is determined after the loop. Per round, in order:

[the loop process]

The decision rides on the SUM of the channel — one expedition is a part. Scout effort (field size / tokens) SHOULD scale
with the expedition's consequence — a bigger field raises the report's accuracy probability.

### Loop validation

After a loop is completed, or reaches the end of the initialisation, the director should make an evaluative audit of
the results, and give it to the user for consideration. Metrics for evaluation should include:
- **Canary:** one, or some scout reports should surface a clue(s) that was NOT given in the genesis clue set. This MUST
  be given by the user, eg. qwen-3.8 will say "my mistake", and this is a user observed clue within a bug surface. The
  user MUST be asked for the canary(s) BEFORE the loop starts; a missing canary is a report problem, not a natural
  corpus absence.
- **Convergence:** the DIFF goes quiet; a wildcard still matching on un-promoted parts = the signal for more rounds.

The loop's state derives from the database (the state of its tables).

## REASONING

### The scout prompt set

Re-derived as a whole set each round, in context of the new facts — never one prompt at a time; the set is the mandate's
content, in-flight under the round's UID, discarded at the commit. Prose: the per-prompt rationale. Reads: the pool's
members, the prior round's report, the net's state (the diff), the verified instances (the context rounds), the
instance-bound inputs. Writes: none — the set is derived. Pointers: each prompt points at the pool members and the
report evidence it rests on.

### The pool (the mandates)

The live membership is data; the pool-reasoning is prose.
- Prose: why this hypothesis stands, what the evidence drove.
- Reads: the report, the net's state; at genesis, BUG / TAXONOMY.
- Writes: the pool's membership — discard / replace / create.
- Pointers: each member's driving evidence points at the report uids; the prose points at the members.

### Report verification

The verdicts are data; the adjudication is prose. 
- Prose: per marked row, did the error / confusion actually occur, and its judgment.
- Reads: the marked report rows, the trace DB (e.g the events, the churn, etc).
- Writes: the verified rows (instances), the round's summary (the director note).
- Pointers: each verdict points at the report row and the trace evidence observed.

### Gate / loop validation

The metrics are data (the census, the diff, the pool's state, the instances); the evaluation is prose. 
- Prose: the coverage (faces and task shapes), the canary, the convergence — and the gate's discard / replace / create.
- Reads: the census + diff, the pool, the report, the instances, the instance-bound inputs (the canary).
- Writes: the pool's membership (the gate's discard / replace / create). 
- Pointers: the evaluation points at the metrics and the pool's state.

## The round sequence

Establish first; the evidence then shapes the POOL (Scout method). R1–RN are initialising rounds; the POOL is re-evaluated
at the gate (after RN) and rewritten before RN draws.

### R1 Triage

The one round scoped on the whole (safe: the classes are disjoint and evidence-defined; cross-contamination has nowhere
to go). Mandate: evaluate the given genesis-mined parts; classify each, in this operational order:

- [the faces]
- **noise** — the remainder; each report row carries the scout's label.

In R1 the mine stands as-is — the triage round judges the faces; the net's rounds are the narrowing rounds. 

#### Verification (the director)

Per marked report row against the opencode/INCIDENT database: did the error actually occur? The round's summary rides in a director note.

It produces:

- proof of the foundational mechanism (the faces are real, at measurable rate);
- the candidate populations's first possible rows (the candidates are populated from R1 and grow every round);
- the first evidence for the gate.

Rates are window-scope (N-tagged); the verified instances are whole-scope facts.

### RN - Initial Context

What patterns surround the verified rows: eg. simple direct edit, complex multi-step task, or a pattern not yet considered. RN = each individual face.
Field = the verified set (--instances) + the trace. Output = POOL material.

### Gate (after RN)

Discard / replace / create on the report evidence; the POOL is rewritten before RN draws.

### RN–10 Focus + narrow

The POOL's mandates, one per round; the net narrows on the standing logic (wildcard promotion, trashcan, whole-checks).

### Sniff

Constant, rounds 1–10: every report carries the new clues and new patterns found in scope; an empty list is itself a
finding.

### Stop

After each loop: the agent evaluates everything and reports to the user; the user and the agent decide together: if another loop is started,
and how many scouts it will dispatch with which mandates.

## Scout method

[The mechanics of one round.]

### Mandate

One hypothesis from the POOL, per expedition. The scout's marks stay content-only; the mandate scopes the scout's 
reasoning — the judgment over the field, the pattern read, the glimpses feeding the net and the POOL — and its breadth
sets the report's clarity: the judgment attaches to one causal shape. The census shape is the exception (R1), and it is
safe where the classes are disjointed and evidence-defined.

### The pool

The director's POOL — the division of the WHOLE. The pool is made as a consideration of what comes after the scout —
the categories that will align to the load stage's columns, the reproduction materials. At genesis it is an HYPOTHESIS: the
director's best inference from the task, the harness (opencode), and the bug (BUG).

It is fluid: per report, the director

- **discards** — disproven (a new one is created);
- **replaces** — a newly gleaned hypothesis beats a remaining one (a swap);
- **creates** — gleaned: a noise label that names the shape the part belongs to is a mandate in seed form; or from task
  / harness / bug.

Each round's mandate is the director's choice: R1–RN from the sequence, RN–10 from the POOL's current state.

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
2. The report format — declares the round's vocabulary (which values it uses) and the noise-label requirement.
3. The BEWARE line, in these words: "BEWARE — when you are making an evaluation on the context of the match, the part
   MAY ALSO include the match because it is ALSO the subject of discussion (meta)."
4. One boundary line: the report's content spec is the boundary — instances and evidence (quotes, counts, N tags); the
   report is the scout's complete output (the stopping condition). A subagent has no concept of an external decider;
   naming one frames the very decision it is to withhold — the content spec alone draws the line.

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
- Censuses compare to the mine output, not to a remembered number.

