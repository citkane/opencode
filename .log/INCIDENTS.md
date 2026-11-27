# INCIDENTS — the incident log

**Gate:** this is an incident log to assist with analysis. Its entries are
evidence pending analysis; the analysis is a separate, later step.

Template:

    ### <date> — <short title>

    **What happened:** <what happened>

    **Suspicion:** <error face / corruption face>

    **Reconstruction:** date/time, session id, branch + git hashes, trace DB location, host binary

**Reconstruction note — the tool span in the current harness:** the legacy
tool-span table (`session_part`, rows of `type='tool'`) is no longer written
in this DB after 2026-11-24 16:14. The current harness carries the tool span
in `session_message`: `type='assistant'` messages, `content` blocks of
`type='tool'`, each with `state` = {status, input, metadata, content} —
`input` is the submitted tool arguments byte-for-byte (a submitted edit's
oldString is recoverable), `content` is the tool's result text, `status` is
completed / error. Session metadata (id, model, agent) is in `session_v2`.
Verified 2026-11-26.

**Location map (the 2026-11-27 reorg):** entries below predate the reorg;
their locations resolve as:
- `REASONING.md` → `production/PRODUCTION.md` (renamed PRODUCTION)
- `SCHEMA.md` → dissolved: the pipeline → `scaffold/SCAFFOLD.md` +
  `scaffold/EXTRACTION.md` / `TRANSFORM.md` / `LOAD.md`; the deliverable →
  `production/PRODUCTION.md`
- `bug-reproduction/scaffolding/SCAFFOLD.md` → `scaffold/SCAFFOLD.md`
  (the scout content split into the stage files)
- `bug-reproduction/DATA.md`, `data.sqlite` → `data/DATA.md`,
  `data/data.sqlite`
- the scout code → `src/scout/`, `src/event/`, `src/specimen/`
- the logs → `.log/` (this file, BUILD)
- `bugdef/` (BUG, TAXONOMY), AGENTS, TERMS — unchanged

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

### 2026-11-27 — a verification script composed from an idiom's shape garbled the bytes; the first adjudication was asserted

**What happened:** in the TBC curation round, the verification sweep
reported a blank line inside the TBC section; I ran a self-authored awk
command to print context around it — the outer main loop located the
blank, an inner `for(i=NR-3;i<=NR+3;i++)` with `getline l` printed the
surrounding lines. The output was garbled: labels 168–201 (not
blank±3), content continuous to EOF, the final line (`| 31 | dispatch`)
printed 8×. I adjudicated to the user that "the script desynced, the
data is fine" — directionally right, but asserted without evidence, and
I withheld the log ("nothing to log"). The user pressed ("Verify"); the
actual adjudication ran the next turn: the submitted command and
recorded output recovered from the trace DB (seq 2997), the command
re-run verbatim against the current file, the two outputs
byte-identical — the command deterministically produces the garble.
Mechanism (verified): `getline l` without a file argument is a second
consumer of the main input stream — every call advances NR, the moving
half of the loop bound `i<=NR+3`, so the bound chases i to EOF; at EOF
`getline` returns -1 without altering `l`, so the last line prints
repeatedly. For a 198-line file with the blank at line 171: labels
168–201, 34 prints, 8 copies of the final line — exactly the observed
output. Composition-fallacy shape: each line of the script is
individually idiomatically correct (sed's one-shot range shape ported
by hand into awk's streaming model); the defect exists only in the
interaction.

**Suspicion:** corruption face — confusion during verification (the
AGENTS trigger was extended this round to cover verification: "was I
confused during editing or verification?"). Error face clear: no tool
error, status completed, exit 0. The channel was clean; the transform
was defective. The letter of the procedure was honored (shell-read
bytes) and its spirit violated: the bytes were the output of a
transformation I had just authored and never executed — a channel
guarantee ("shell-read bytes are evidence") extended to a novel
transform. Channel-trustworthy ≠ content-trustworthy. Model-side; same
class as the 2026-11-27 pre-wrap-bytes entry — composition from an
unverified mental model (a one-shot sed range idiom) instead of the
primitive's verified semantics. Aggravating: the garble carried the
signature of file corruption (duplicated line) and was nearly used as
evidence of that; the first adjudication was asserted, and the log was
withheld until the user pressed. N=1.

**Reconstruction:**
- Date: 2026-11-27; the bad command ran 14:40:56 UTC (seq 2997); the
  adjudicating re-run 14:51:06 UTC (seq 3046)
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build)
- Branch: `pr-reporting` — HEAD `646b197379`
- Trace DB: `~/.local/share/opencode/opencode.db` — the submitted
  command and recorded output at `session_message` seq 2997 (status
  completed); a verbatim re-run of the extracted command is
  byte-identical to the recorded output (clean diff)
- Host: unverified this session; last elected host `binary/opencode_2.2.5_old`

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

### 2026-11-25 — an edit composed from a mis-remembered render failed; the cause was attributed to the user

**What happened:** in the "move the chain into BUG.md" round, the first of two
edits (the gate tightening + chain insertion) failed not-found. The oldString
was a paraphrase of the gate as read at session start — it dropped the middle
clause "is part of the bug definition — the mental model over these facts" —
rather than the read's bytes. On failure I did not recognize my own
transcription error; I reported in the yield that "the gate text had drifted
from my stale read (your edit)", attributing the change to the user. The user
rejected this ("I did NOT edit the gate"); the shell-verified true bytes show
the gate stood exactly as my session-start read rendered it — the file was
correct at both read and edit time, and only my oldString was wrong. The edit
was retried against the exact bytes (succeeded).

**Suspicion:** corruption face — the failure was in the composition (my
oldString diverged from the bytes I had read), compounded by a false
attribution to the user. The error face (not-found) adjudicated that a real
mismatch existed. Whether the paraphrase is a harness read corruption or a
model-side transcription error is the open question: the read output in
context shows the full gate text, so the model-side is the stronger candidate,
but the read cannot be re-verified byte-for-byte.

**Reconstruction:**
- Date: 2026-11-25, 23:27 UTC at report time
- Branch: `pr-reporting` — HEAD `646b197379` (unchanged since session start;
  the gate was modified only by my retried edit)
- Trace DB: `~/.local/share/opencode/opencode.db`
- Host: `binary/opencode_2.2.5_old` (the elected pre-PR host)

### 2026-11-26 — an edit composed from memory failed not-found; its batch sibling landed

**What happened:** in the "add the ETL / data-science terms to the Scaffold
global" round, the first of two batched edits to TERMS.md failed with
"Could not find oldString". The oldString was composed from context memory of
a file I had written a few turns earlier (the "hinge is pure" round), not from
a fresh read — it carried "the judgment **of** its results" where the file
carries "the judgment **over** its results" (shell-verified, `sed -n 50p`).
"of" and "over" differ in content, not whitespace: were the mismatch real,
the mask / typographic tiers (whitespace-related) are not implicated. The
error's own "closest lines" render carried "over", agreeing with the shell
bytes — in this incident the missHint surface was honest (contrast: the
2026-11-25 read-render corruptions). The second edit of the same batch (the
anchor row → "foreign key") landed. The failed add was retried in the
following round against the shell-verified block (succeeded).

**Suspicion:** error face (an obvious tool error during an edit; the shell
fallback for byte verification). The composition-side candidate was
adjudicated by a shell read of the trace DB (the reconstruction note): the
submitted bytes are in `session_message` — seq 1147 (the failed edit, 20:53)
submitted "of"; seq 960 (the successful `write` of the same line, 18:48)
submitted "over", the bytes that landed, shell-verified in the file. The
harness write path is excluded; the divergence was born in the composition of
the failed edit — the same class as the 2026-11-25 "mis-remembered render"
entry. N=1.

**Reconstruction:**
- Date: 2026-11-26, 21:50 UTC at report time
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build)
- Branch: `pr-reporting` — HEAD `646b197379` (unchanged since session start)
- Trace DB: `~/.local/share/opencode/opencode.db` — this session carries no
  `session_part` rows (the current harness's tool span is in
  `session_message`; the reconstruction note); the failed edit event recovered
  at `session_message` seq 1147
- Host: unverified this session; last elected host `binary/opencode_2.2.5_old`
  (the only binary present)

### 2026-11-27 — an edit composed from the pre-wrap bytes failed not-found; its 14 batch siblings landed

**What happened:** in the "SCAFFOLD bullet-ify + title-case" round, the
round's flow was: a full `write` of SCAFFOLD.md, then a shell re-wrap script
(re-wraps every prose block to 120 columns), then a full read-back, then a
batch of 16 `edit` calls. One of the 16 (the Wildcard block) failed with
"Could not find oldString". The submitted oldString carried the tail
"…post-loop\nanalysis." (the break as in the `write`'s content); the file
carried "…post-loop analysis." (the script had joined the line). The two
differ by one line break, and the content is otherwise identical — the
mask / typographic tiers (whitespace-related) are not implicated; the
re-wrap is a content-neutral transformation the composition failed to apply.
Aggravating detail: the post-wrap bytes were in context at composition —
the round's own read-back carried the joined line — and the other 15
oldStrings of the same batch were composed against those post-wrap bytes
correctly. The failed one alone was composed against the pre-wrap copy.
The retry (against the read-back bytes) succeeded. Note: the byte
verification this round used the `read` tool (a corruption face), not shell;
the retry's success and the `session_message` inputs below adjudicate
anyway. (Same round, not an edit: the re-wrap script was first submitted to
the `execute` tool, a JavaScript runner, as Python — a model tool-selection
error, no file touched.)

**Suspicion:** error face (an obvious tool error during an edit). The
composition-side candidate was adjudicated by a shell read of the trace DB
(reconstruction note): the submitted bytes are in `session_message` — seq
2041 (the failed edit, 11:21 UTC) submitted the split line, byte-identical
to the `write`'s content from earlier in the round; seq 2119 (the retry,
11:37) submitted the joined line, which matched the file. Both spans are
model-side artifacts (my write; my script's output); the harness write and
read paths are excluded. The divergence was born in the composition — a
stale in-context copy (pre-wrap) chosen over the verified post-wrap bytes
that were also in context. Same class as the 2026-11-26 "of/over" entry;
this one adds that the correct bytes were present and unused. N=1.

**Reconstruction:**
- Date: 2026-11-27, 11:45 UTC at report time; the failed edit at 11:21 UTC,
  the retry at 11:37 UTC
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build)
- Branch: `pr-reporting` — HEAD `646b197379` (unchanged; SCAFFOLD.md
  uncommitted, modified only by this round's edits)
- Trace DB: `~/.local/share/opencode/opencode.db` — the failed edit event
  recovered at `session_message` seq 2041 (status error), the retry at
  seq 2119 (status completed); the tool span is in `session_message`,
  not `session_part` (reconstruction note)
- Host: unverified this session; last elected host `binary/opencode_2.2.5_old`
- Note: the incident log moved — the tree was reorganized between rounds
  (logs → `.log/`, DATA → `data/`, REASONING → `production/`, scout code →
  `src/`, SCAFFOLD split into EXTRACTION/LOAD/TRANSFORM in progress).
  This entry's `read` of the old log path failed because the file was
  moved, not because of a corruption.
