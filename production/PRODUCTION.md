# PRODUCTION — the production stage's persistent reasoning state (edit-contract / P13)

## What this is

- The **anti-amnesia binder**: the production stage's claims, carried across compactions and sessions. The whole
  document is mutable — it does not fight change: a claim is added when discovered, removed when disproven;
  superseded claims are discarded, not archived. Each claim carries an epistemic status (hypothesis / verified).
  As temporal metadata arises, it SHOULD be logged into the database, and when a fact is established, this
  document SHOULD be updated.

- **Only DATA is truth**. Read every "current" as "what we are trying now, because of what DATA said, and
  it may change." A vehicle shape, a trap design, a prompt phrasing — a leading candidate — is to be improved
  against DATA, not a requirement. Where something is actually verified, state it as such; where it is only
  unverified, leave it readable as such.

- **N tags.** A part-check licenses at most a part-scope claim, tagged with its sample size (N). A whole-verdict
  requires the whole: the full population for data claims (a query over all rows), the full text for reasoning
  claims.

- **Control.** The user retains full manual control. After each turn: "have I discovered something important that
  may change PRODUCTION?" If YES — present the finding for discussion and YIELD. The model improves this document
  ONLY on the user's explicit instruction — the instruction is not a pinned state — working the document as a
  contextual whole; one improvement completes in one turn, then yield.

## Deliverable. 
A corpus of document(s)/prompt(s) that reproduce the bug reliably — a minimal reproduction, required for the PR. 
Reproducing is harder than fixing: the fix is a code fact (the Bug definition above); the reproduction needs the 
TRACE — the ordered sequence user turn → reasoning → edit event → tail. The trace DB holds every trace; it does not
index them.

## Current focus

The ETL pipeline is under construction, and the production stage awaits it's completion.

## The faces

The vocabulary is in TERMS (Global): the three face rows under `face`. The proof work — where each face
is proven:

- **error** — the harness: the error is logged in the trace. No judgment needed.
- **confusion** — the trace: the churn is observed; captured and proven at the byte level.
- **corruption** — the file: proven in one place only — INCIDENT — by the file's bytes captured before/after;
  the opencode database cannot give file bytes, so the load (trace-sourced) cannot prove it.

A realization lights a subset, not one: the faces are independent evidence channels, and the loop looks
for each separately.

## The modes (the vocabulary of the realizations)

| mode | code | face | verification |
|---|---|---|---|
| M1 | A1 | error | drift uniform; reasoning: the rendered after-colon counts (rptr) |
| M3 | A1 | error | a col-0 line sent at 1sp |
| M5 | A1 | error | mixed +1/0 drift |
| M6 | A2 | error | the tab line in the drift; confirmation is a judgment |
| M4 | A7 | error (bare) | a sent line carries the prefix (scripted-only) |
| M7a | S-SP0 | corruption | the file byte-audit — no error to observe |
| M11 | A3 | corruption | the file byte-audit |
| A8 | A8 | corruption | an audit that knows to look — unobservable in the data |
| M10 | S-LDC | corruption | copied the sibling's lead vs drafted freely (judgment) |
| M8 | Q-LAD | confusion | every rung is a new composition event |
| M9 | Q-ESC | confusion | the audit allowlist composed from the same ambiguous read |

The gravities (which shapes dominate, the noisy floor, the non-contract classes) are population claims — stale at
data genesis; they re-derive when the population is true.

## The trigger shape

Triggers:

- **A large uniform block re-composed from the `NNN: ` render.**

- **Under load: a re-quote of a region the file has shifted under the subject's model.**

It fires as **M1** (error) or **M10** (corruption).

The unifying condition: whole-unit re-composition — a span the subject could not avoid quoting in full, with
content it had to make, not copy. A mode is a population of shapes, and one instance is a part.

The channel is open only if the lead enters the match: the span is composed from the render, anchored on a full
line, not on an interior token.

### The grammar (verb → live modes)

The task verb determines the composition mechanic a sentence invokes.

| verb | newString | live modes | note |
|---|---|---|---|
| substitution | a light edit | M10 dormant | — |
| insertion | the new line is 100% model-drafted | M10 live; M1 | the error M1 is on the re-typed anchor block (oldString); newString is spliced after the match |
| deletion | the oldString's EDGE is the boundary | (audit-only) | consume the following blank or leave it? a left-behind double blank is a corruption the matcher cannot express |
| move | the line is re-drafted at B from its render at A | M10 | two spans, two compositions; the trap travels or normalizes |
| rewrite | a template that literally starts with a space | M1 | deterministic route into the M1 byte shape (file's 3sp + template's 1sp = 4sp): the leading space reads as CONTENT |

## The data (how to fetch facts)

- **Interface.** DATA (the database API) — the fact base. It returns statistics, never bytes.

- **Judgment.** A mark is a hypothesis; its acceptance makes it a fact. Verdicts are recorded here, never written
  back into DATA.

- **The faces' data flow.** The trace holds error (the logged event) and confusion (the churn: model text +
  tool events); it does not hold file bytes. The load carries the two trace-observable faces; corruption is
  the audit's verdict — proven by INCIDENT's before/after byte-capture.

## Fallacy scope

The bug is the fallacy instantiated — every line decodes clean; the joined span fails. The study makes the same
move: it judges a property of the whole from samples of the parts.

After any reasoning, consider the fallacy in context of the decisions that belong to it, and only then proceed.

