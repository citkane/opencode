# INCIDENTS — the incident log

**Gate:** this is an incident log to assist with analysis. Its entries are
evidence pending analysis; the analysis is a separate, later step.

Template:

    ### <date> — <short title>

    **What happened:** <what happened>

    **Suspicion:** <error face / corruption face>

    **Reconstruction:** date/time, session id, branch + git hashes, trace DB location, host binary

## Analysed

### 2026-11-23 — the self-episode: a corruption-face realization of the bug (hypothesis)

The SCAFFOLD.md clarity fix (a five-character insertion, "SANE population" → "SANE data population") ended in
completed edits whose newString carried the paragraph's lines re-wrapped: in two of the three re-wraps the carried
line's break landed at the file's line boundary + 1, and the tail word leaked onto its own line ("the", then "and").
No error; the divergence was caught on read-back; the tail followed the doubt pattern (three edits, each fix
exposing the next stranded word). Face: corruption. Leading reading: this is a realization of the bug in this
study's own session — the composition event on its own subject — and the suspected birth mechanism is the pre-PR
grep render's join.

The mechanism, from source (verified byte-identical to the host in use): ripgrep splits at the file's line lengths
and the row text carries its own terminator (`ripgrep.ts:268`); grep renders the preview row with that terminator
(`grep.ts:54`); `lines.join("\n")` (`grep.ts:61`) is where the join's `\n` is born. Pre-PR, the LF face: every
preview is double-terminated and the blank line sits inside the copy space, unattributed on the surface (BD-3,
BD-4) — the file's line boundaries stand in the subject's context as hard breaks. The read render supplies the
delimiter space whose width is the run-keeping +1 (BD-1).

For:

- The face matches the corruption definition: a write landed without an error, the bytes diverged from intent,
  discovery on read-back, the doubt-pattern tail — the retry re-quotes through the same ambiguous render, the
  failure compounds across retries (interrelationship point 5).

- The tool span is proven faithful: for each edit the post-edit bytes equal the pure substitution of the logged
  oldString → newString (the inputs recovered from the trace DB). That excludes the tool span as the generating
  mechanism and points at the composition span — the documented birth site: "the failure is born in the composition
  event; the code decides only the face."

- The break lengths, counted against the file's actual lines (70 / 72 / 72 chars at the drift site): re-wrap one's
  breaks at 71 and 72, re-wrap two's at 73 — in each, one boundary held exactly and the other sits at boundary + 1,
  the delimiter-space width, the run-keeping shape (the per-line mixed selection, the M5 shape, transposed from the
  indent axis to the wrap axis). The stranded word is the tail of the re-flowed line.

- The pre-PR artifacts were in context at decode time: the read (20:06:17) and the grep (20:06:54, whose
  double-terminated previews carried the content) immediately preceded the first drifted edit (20:09:32).

Against / open:

- N=1 episode (two drifts within it).

- The composition span itself is not in the record — the decode is not observed. The break lengths fit the
  inherited-surface reading and a free re-wrap at the file's boundaries alike; no byte comparison adjudicates
  between them. The substitution check adjudicates the tool span only.

- The population decides: whether this footprint (breaks at boundary + 1, stranded tail word, the pre-PR artifacts
  in context, corruption face) occurs at scale is the scout loop's question, not an introspection question.

The lessons (hold whatever the hypothesis resolves to):

- A completed edit + bytes diverged from intent is a corruption-face candidate. It is auto-classified neither as a
  false positive nor as the bug on the tool span alone.

- The part-check licenses a part-scope claim: the chain is render → sent → logged → file, and the tool span is one
  part of it. Declaring the incident's verdict from one span's faithfulness is the fallacy this study names —
  committed in this study's own hands on this episode, and corrected by the same rule.

- The break-length comparison is a verification instrument: the sent span's breaks against the file's actual line
  boundaries — a cheap whole-check, the boundaries being a mechanical fact — alongside the file byte-audit.

- User observation (the scout verifies per round): the hesitation vocabulary (the "hmm" family, the "wait"
  framings) marks meta-code confusion — the subject's own utility code diverging from reality — and the reaction
  can land when the corrupted artifact later misbehaves: a long-range join (marker → preceding edits to the touched
  file → byte audit) that the per-event join structurally cannot see. The composition-event stage's join is
  cross-event by design.

## To analyse

### 2026-11-24 — reflow round: corruption-face suspicion

**What happened:** during the "re-wrap AGENTS to 120 columns"
round, consistency in edit resolution led to model confusion: the
reflow script's consistency check failed on two consecutive runs,
and the file's state could not be verified from the harness's own
read-outs. The round ended with the reflow committed.

**Suspicion:** the corruption face.

**Reconstruction:**
- Date: 2026-11-24, 17:15–17:51 local (GMT)
- Session: `ses_dfcb14f35ffeGykkexW18F2VlD`
- Branch: `pr-reporting` — baseline `91acedc1c2`, reflow commit
  `232b382f00`
- Trace DB: `~/.local/share/opencode/opencode.db`; this span's tool
  events live in `session_message` (in this session `session_part`
  stops at 16:14)
- Host: `binary/opencode_2.2.5_old`

### 2026-11-25 — session-start read render corrupted a line break; an edit composed from it failed

**What happened:** in the "update BUG.md with the deep-dive findings" round,
the fourth of four edits (the BD-10 second-lenient-surface addition) failed
with not-found. The oldString was composed from the BD-10 region as rendered
by a `read` tool call at session start; that render carried the line break at
"…`edit.ts:89`) — the" / "hint can vote lines…". The file's actual bytes —
verified with shell tools against both the working tree (`sed` + `cat -A`)
and the committed HEAD (`git show`) — carry it at "…`edit.ts:89`) —" /
"the hint can vote lines…". The rendered span contained a byte sequence the
file never held; the edit composed from it failed. The error's own
"closest lines" render was not trusted; the region was re-fetched via shell
and the edit retried against the verified bytes (succeeded). The other three
edits of the same round (BD-3, BD-7, AGENTS load order) landed against
regions whose renders matched the bytes.

**Suspicion:** corruption face — the harness's own read surface rendered a
corrupted line break of BUG.md at session start, and the composition
decoded it without a whole-check. The error face (the not-found) was the
honest signal that adjudicated it.

**Reconstruction:**
- Date: 2026-11-25, 05:27 local (GMT) at report time
- Session: `ses_defc076a2ffeVQ4w6XzLEtboat`
- Branch: `pr-reporting` — HEAD `ec5471d7e1` (unchanged since session start;
  the corruption is a render, not a file change)
- Trace DB: `~/.local/share/opencode/opencode.db`
- Host: `binary/opencode_2.2.5_old` (the elected pre-PR host)

### 2026-11-25 — second realization of the same round: the session-start read render corrupted a SCAFFOLD indent

**What happened:** in the bugdef-move round, the SCAFFOLD.md link fix
(re-pointing `BUG.md` → `bugdef/BUG.md`) failed not-found. The oldString
was composed from SCAFFOLD.md's session-start read render, which carried
the line at 3-space indent; the file's actual bytes (verified with shell
`sed` + `cat -A`; the file unmodified since HEAD per git) carry 2 spaces.
The render contained an indentation the file never had; the edit
composed from it failed, and the retry against shell-verified bytes
succeeded. Same render event and mechanism as the preceding entry, a
different byte shape (indent width vs line-break position): one
session-start read batch produced two corrupted surfaces, each
adjudicated by the error face plus shell.

**Suspicion:** corruption face — the harness's own read surface rendered
corrupted bytes, and the composition decoded it without a whole-check.

**Reconstruction:**
- Date: 2026-11-25, the round after the preceding entry (which reports
  at 05:27 GMT)
- Session: `ses_defc076a2ffeVQ4w6XzLEtboat`
- Branch: `pr-reporting` — HEAD `ec5471d7e1`
- Trace DB: `~/.local/share/opencode/opencode.db`
- Host: `binary/opencode_2.2.5_old` (the elected pre-PR host)
