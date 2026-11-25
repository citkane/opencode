# REASONING — persistent reasoning state (edit-contract / P13)

## What this is

- The **anti-amnesia binder**: the valuable frontier logic that must bridge compactions and sessions. FLUID, mutable,
  point-in-time. Superseded claims are discarded, not archived; the document must not carry misleading or stale
  artifacts.

- **Only DATA is truth** (`bug-reproduction/DATA.md`, the named operations). The current failure
  population is STALE — the scout stage is rebuilding it (the loop: SCAFFOLD.md); until it is true again, population
  claims are out of this document, and the mechanism, the method, and the constructions stand. Read every "current" as
  "what we are trying now, because of what DATA said, and it may change." A construction (vehicle shape, trap design,
  prompt phrasing) is a leading candidate to be improved against DATA, not a requirement. Where something is actually
  tested, state it as such; where it is only a guess, leave it readable as one.

- **N tags.** A part-check licenses at most a part-scope claim, tagged with its sample size (N). A whole-verdict
  requires the whole: the full population for data claims (a query over all rows), the full text for reasoning claims.

- **Control.** The user retains full manual control. After each turn: "have I discovered something important that
  may change REASONING?" If YES — present the finding for discussion and YIELD. The model improves this document
  ONLY on the user's explicit instruction — the instruction is not a pinned state — working the document as a
  contextual whole; one improvement completes in one turn, then yield.

# Current focus

The scout stage: rebuild the CORRECT data population so DATA is true again, and read the minimal reproduction corpus
out of it. The loop is SCAFFOLD.md's (the net, the mine, the field, the report, the verification into instances); the
cursor is the database. The reproduction needs the ARC — the ordered sequence user turn → reasoning → edit event →
tail; the trace DB holds every arc; it does not index them. The scout's clue net is the disposable pre-filter that
finds candidate reasoning parts cheaply; the director verifies the marks against the trace DB; the verified rows grow
the load (the instance table).

## The modes (byte-shape identifiers — the vocabulary of the realizations)

| mode | face | byte shape (birth) | verification |
|---|---|---|---|
| M1 | error | a uniform positive offset on every aligned line — +1 (run-keeping on `NNN: `) is the run-keeping shape; +2 (convention-import) once, our run 12 | drift uniform; reasoning: the rendered after-colon counts (rptr) |
| M3 | error | a col-0 line sent at 1sp (the separator read as the lead) | a col-0 line sent at 1sp |
| M5 | error | a mixed subset +1 (per-line decode selection) | mixed +1/0 drift |
| M6 | error | a tab line in a space-indented document | the tab line in the drift; confirmation is a judgment |
| M4 | error (bare) | a line carries `NNN: ` as content | a sent line carries the prefix (scripted-only) |
| M7a | corruption + corrupt | a blank sent as `" "` where the file has `""` | the file byte-audit — no error to observe |
| M11 | corruption (mask) | a trailing-space delta, either direction (the `trimEnd` mask) | the file byte-audit |
| A8 | corruption (concealed) | oldString carries a stray `\r` (the grep terminator leak, pre-PR) | an audit that knows to look — unobservable in the data |
| M10 | corruption | a carried line's lead changed old→new (substitution copies the sibling's lead); a shape distinct from M1's +1 | copied the sibling's lead vs drafted freely (judgment) |
| M8 | consequence | the probe ladder after error | every rung is a new composition event |
| M9 | consequence | preemptive shell escape | the audit allowlist composed from the same ambiguous read |

Gravities (which shapes dominate, the noisy floor, the non-contract classes) are population claims — the old
derivation is stale; they re-derive when the scout-stage population is true. Two census terms keep their
definitions:

- **NE** = no recovery surface = a measurement boundary, not a mode.
- **UNCL** = no sent line aligns an echo line = the mechanical floor the C (stale content) judgment splits.

## The trigger shape

The failure is born in the composition event — the decode of the render into a sent span — not in the matcher; the
matcher only decides the face.

Triggers:

- **A large uniform block re-composed from the `NNN: ` render** — the build-agent reproduction: the 11-line 14–18sp
  insertion, uniform +1 (a run fact).

- **Under load: a re-quote of a region the file has shifted under the subject's model** — our run 12: a 7-line block
  sent at a uniform +2 after 13 prior edits (a run fact).

It fires as **error M1** (the re-typed lines drift by a uniform offset; the line tier compares leading whitespace
strictly → "Could not find oldString" + closest-lines echo) or **corruption M10** (carried lines re-indented).

The unifying condition: whole-unit re-composition — a span the subject could not avoid quoting in full, with content
it had to make, not copy. A mode is a population of shapes, and one instance is a part.

The channel is open only if the lead enters the match: the span is composed from the render, anchored on a full
line, not on an interior token (the population anchor statistic is stale — re-derived).

### The grammar (verb → live modes)

The task verb determines the composition mechanic a sentence invokes.

| verb | newString | live modes | note |
|---|---|---|---|
| substitution | a light edit | M10 dormant | — |
| insertion | the new line is 100% model-drafted | M10 live; M1 | the error M1 is on the re-typed anchor block (oldString) — the verified case; newString is spliced after the match |
| deletion | the oldString's EDGE is the boundary | (audit-only) | consume the following blank or leave it? a left-behind double blank is a corruption the matcher cannot express |
| move | the line is re-drafted at B from its render at A | M10 | two spans, two compositions; the trap travels or normalizes |
| rewrite | a template that literally starts with a space | M1 | deterministic route into the M1 byte shape (file's 3sp + template's 1sp = 4sp): the leading space reads as CONTENT |

## The data (how to fetch facts)

- **Interface.** DATA.md (the database API) — the fact base (`data.sqlite`, `mine.out`), the clue net, the mine, the
  field, the report channel, the verification into instances. It returns statistics, never bytes.

- **Judgment.** The scout's context judgment marks (the hypothesis); the director verifies against the trace DB (the
  whole); the accepted row is the fact, the mark stays a hypothesis. Verdicts are recorded here, never written back
  into DATA.

## Fallacy scope

After any reasoning, evaluate the decisions that belong to it in this context.

The bug is the fallacy instantiated — every line decodes clean; the joined span fails. The study makes the same move:
it judges a property of the whole from samples of the parts.
