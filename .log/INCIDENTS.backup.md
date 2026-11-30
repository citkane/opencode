# INCIDENTS — the incident log

**Gate:** this is an incident log to assist with analysis. Its entries are
evidence pending analysis; the analysis is a separate, later step.

Template:

    ### <date> — <short title>

    **What happened:** <what happened>

    **Suspicion:** <error / confusion / corruption face>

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

**Mandate — the corruption face's proof:** the corruption face is provable in one place only — here. An
incident that carries it captures the file's bytes before and after; the opencode database cannot give
file bytes, so no other document can prove it. Pending: INCIDENT becomes a sibling data mine to the ETL
(future turn).

**Face vocabulary (2026-11-27):** the face left BUG: the three faces (error / confusion / corruption) are
declared in TERMS (Global); the proof work is in PRODUCTION. In the entries below, "corruption face"
means the confusion face where it describes the model's churn, and the corruption face where it
describes the file's bytes.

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
preview is double-terminated and the blank line sits inside the copy space, unattributed on the surface (GS — the carry and join,
the stray-blank artifact) — the file's line boundaries stand in the subject's context as hard breaks. The read render supplies the
delimiter space whose width is the run-keeping +1 (RD).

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

### 2026-11-28 — the EXTRACTION re-reads: a confusion-face self-episode (a bounded corruption candidate, not proven)

**What happened:** over the "re-evaluate → proceed → rulings →
objective-voice" turns (2026-11-27/28), the user stopped the loop: the
file did not change or move, though I had read it repeatedly and narrated
it as moving. Verification (mtime + shell re-read, 2026-11-28 13:00 GMT):
- EXTRACTION.md has been unchanged since 2026-11-27 20:29:39 (the user's
  final cleanup save). Every read since then agrees exactly: 220 lines,
  12213 bytes, diff 22+/25- vs c37df3bc97, "recieves" at L15, first-person
  sites at L17/116/117/169/203/206.
- In the objective-voice turn I asserted "the file has moved between
  reads" — a false statement of state. There was no move and no change.
- One byte discrepancy in the read record: two shell reads seconds apart
  in the "re-evaluate" turn showed different DIRECTOR-role lines —
  "Writes the scouts mandate and dispatches its" vs "Writes the scout's
  mandate and dispatches the scout". The discrepancy was visible in my
  own context and was never registered at the time.

**Suspicion:** confusion face (established): the churn (repeated
precautionary re-reads narrated as tracking a moving file), the false
move-claim, and the unregistered byte discrepancy — all observable in the
trace. Corruption face (candidate, not proven): the "dispatches its"
rendering against the disk bytes. The mtime bound: if that read
post-dates 20:29:39, the rendered surface showed bytes not on disk; if
it straddles 20:29:39, the final save landed in the window between the
two reads (a mid-edit save). The evidence available does not separate
the two, and the disputed bytes are not recoverable (the only record is
this transcript). Error face absent: no tool error in the window.

**Reconstruction:**
- Date: 2026-11-28, 13:00 GMT at report time; the file's last write at
  2026-11-27 20:29:39 (the user's cleanup save); the disputed read pair in
  the "re-evaluate" turn (2026-11-27, time unrecorded, near the day rollover)
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build)
- Branch: `pr-reporting` — HEAD `c37df3bc97` (9 files modified, uncommitted:
  the face round + the user's cleanups)
- Host: `binary/opencode_2.2.5_old`; trace DB `~/.local/share/opencode/opencode.db`

### 2026-11-28 — a bad census filter silently emptied its result; caught before use

**What happened:** during the EXTRACTION update round, a cross-document term census (a `grep -rniE` per term, piped
through a `grep -v` meant to exclude the TERMS table rows) returned an empty result for every term — including
`sample`, which the target file contains five times. The exclusion regex was composed from an unverified mental
model of the grep output format and matched nothing as intended; the pipeline succeeded silently.

**Suspicion:** confusion face (self-inflicted composition slip; the empty-against-known-non-empty result is the
signal, registered immediately). Error face absent: no tool error raised — a misleading success. No corruption
candidate: no file bytes were in question — the re-run (plain greps, no filter) returned the same bytes as every
prior read, and no edit was composed from the bad census.

**Reconstruction:**
- Date: 2026-11-28, shortly after 13:00 GMT (the EXTRACTION update round)
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build)
- Branch: `pr-reporting` — HEAD `c37df3bc97` (working tree: face round + user's cleanups, uncommitted)
- Host: `binary/opencode_2.2.5_old`; no harness surface involved — a bash pipeline over shell-read bytes

Analysis (same round): the failure was in the composition, not the read — the file bytes were never in doubt, and
the filter-less re-run adjudicated. Same class as the 2026-11-27 verification-script garble; smaller scale —
caught in-turn, before any use, no downstream state.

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
the fourth of four edits (the MH second-lenient-surface addition) failed
with not-found. The oldString was composed from the MH region as rendered
by a `read` tool call at session start; that render carried the line break at
"…`edit.ts:89`) — the" / "hint can vote lines…". The file's actual bytes —
verified with shell tools against both the working tree (`sed` + `cat -A`)
and the committed HEAD (`git show`) — carry it at "…`edit.ts:89`) —" /
"the hint can vote lines…". The rendered span contained a byte sequence the
file never held; the edit composed from it failed. The error's own
"closest lines" render was not trusted; the region was re-fetched via shell
and the edit retried against the verified bytes (succeeded). The other three
edits of the same round (GS, MT, AGENTS load order) landed against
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

### 2026-11-29 — a Stage 2 edit composed from a mis-read continuation indent failed; the retry against the exact bytes landed

**What happened:** in the INCIDENTS Stage 2 (the schema) implementation
round, one of the edits (the Database-layer re-derivation in
`.log/BUILD.md`) failed with "Could not find oldString". The composed
oldString carried the line "ground truth for" followed by
"the structured half." at column 0; the file (shell-verified against
the pre-edit capture) carried the 3-space list continuation ("   the
structured half."). The session-start `read` had displayed the 3-space
indent; the composition decoded it at column 0. The retry against the
exact bytes landed. The remaining edits of the round (the DATA incident
slice, the EXTRACTION loop-state line, the BUILD gate and state) landed
on first submission. Same round, minor: one composed line in
EXTRACTION.md ran 214 chars (over the 120-col wrap) — caught on the
post-write read-back, re-wrapped to 119/93.

**Suspicion:** error face (an obvious tool error during an edit; the
shell fallback for byte verification). The composition-side candidate
was adjudicated against the pre-edit capture (the shell-read bytes):
the submitted oldString and the file bytes differ only in the
continuation indent; the harness write path is excluded (the retry
landed on the exact bytes). The divergence was born in the composition
— a mis-read continuation indent. Same class as the 2026-11-26
"of/over" entry. N=1.

**Reconstruction:**
- Date: 2026-11-29, ~18:15 UTC at report time
- Session: `ses_dd78d9099ffeIrNBtrgCZ6z2AO`
- Branch: `pr-reporting` — HEAD `c37df3bc97` (unchanged; the Stage 2
  edits uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in
  `session_message`)
- Host: `binary/opencode_2.2.5_old` (the only host present; not
  verified with the user this session)

### 2026-11-29 — the reflow script flattened BUILD's list structure into
prose; the corrupted bytes were installed, caught on read-back,
restored from the byte capture

**What happened:** the turn's task was the EXTRACTION cleanup, the
reflow of `.log/BUILD.md` (457 lines, 72-col) to the AGENTS 120-col
wrap, and four future plan headers. The reflow was scripted
(`/tmp/opencode/reflow.py`). Three defects, found in order:

1. A heading followed by a list with no blank line was joined into the
   list's text (found in test, before any file was touched).
2. A list following a paragraph with no blank line was flattened into
   the paragraph — the INCIDENTS plan's Stages 2–4 lost their list
   structure (the file's list-item count 61 → 34).
3. `textwrap`'s default `break_on_hyphens=True` split hyphenated words
   across lines (`Whole-consistency` → `Whole-` + `consistency`).

Defect 2 was installed: the reflowed output (carrying the 8 content
edits) was copied to `.log/BUILD.md` at 15:41–42 UTC before the
post-install verification caught the flattening. The file was restored
from the pre-edit capture
(`incidents/captures/BUILD.md-2026-11-29T153745Z`; the restored bytes
byte-identical, sha `de534867…`). The script was fixed (a block split
where a list item follows a non-list line; `break_on_hyphens=False`),
the 8 edits were reapplied to the restored file, and the re-reflow —
verified as a pure rewrap, the word-level diff against the capture
showing only the 8 intended content changes — was installed at
16:02 UTC.

The post-install checker that first exposed the flattening was itself
defective: it collapsed whitespace per line and so compared line
*grouping* (72-col vs. 120-col), not word content — it could not have
proven a pure rewrap. The verification was rebuilt as a word-stream
diff (all whitespace → a single-space stream; empty = pure rewrap); it
is what caught defect 3.

Same round, minor: (a) one `edit` failed not-found — the oldString
included `the` from the end of the previous line (`…and the` / `  AGENTS
transition note are retired.`), composed against the 72-col context
copy across the line boundary; the retry succeeded. (b) the first
capture `cp` failed — `incidents/captures/` did not exist (git does not
track empty directories); created, retried, capture verified.

**Status:** pending

**Reconstruction:**
- Date: 2026-11-29, 16:05 UTC at report time; the corrupted install
  15:41–42, the restore 15:42–46, the clean install 16:02 UTC (the
  file's mtime)
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build; created
  2026-11-26, continued across days)
- Branch: `pr-reporting` — HEAD `c37df3bc97` (unchanged; `.log/BUILD.md`
  modified, uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in
  `session_message`)
- Host: `binary/opencode_2.2.5_old` (the only host present)

**Proof:** present — the pre-edit capture
`incidents/captures/BUILD.md-2026-11-29T153745Z` (sha `de534867…`); the
corrupted output on disk at `/tmp/opencode/BUILD.reflowed.final` (15:41
UTC; the flattened Stage 2 bullet visible:
`…scoped to. - entry — identity…`); the script at
`/tmp/opencode/reflow.py` (the final fixed version — the two defective
versions are not preserved; the test-run mtimes,
`BUILD.reflowed.test` → `.v4`, 15:31–15:51 UTC, carry the sequence).

### 2026-11-29 — a read render dropped a word from a BUILD line; an
edit composed from it failed not-found; the raw bytes adjudicated

**What happened:** the task was the surgery on BUILD's meta-framing
section — removing the content that conflicted with AGENTS's
evaluative save rule (the mechanical "each yield writes" claim). The
`edit` composed from the section's read render failed not-found. The
byte inspection (cat -A) showed the divergence: the first render had
dropped a word from the line — "1. Each stage edits only in-scope
documents" against the file's "only the in-scope documents". Both
renders carried the same sha (`67180b15…`): the file had not changed;
one render was corrupted. The raw bytes adjudicated (a python read,
via the shell — the only trusted path): the file carried "the" all
along; the first render dropped it. The surgery re-ran as a
byte-asserted line-range rewrite (`/tmp/opencode/metacut.py`): every
premise asserted against the raw bytes, the replacement content new
(not composed from a render), the result verified by a word diff
against the capture and a re-read from the written bytes.

Same round, minor: the rewrite script dropped the file's trailing
newline (a split-artifact assumption, written unverified); caught on
post-write verification, restored with a byte append.

**Status:** pending

**Reconstruction:**
- Date: 2026-11-29, ~16:55 UTC at report time; the failed edit and the
  byte inspection between 16:25 and 16:43 UTC; the rewrite 16:43; the
  newline restore 16:53
- Session: `ses_deabc0446ffe0z3Qs07uj9Whki` (agent: build)
- Branch: `pr-reporting` — HEAD `c37df3bc97` (unchanged;
  `.log/BUILD.md` modified, uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in
  `session_message`)
- Host: `binary/opencode_2.2.5_old` (the only host present)

**Proof:** present — the pre-edit capture
`incidents/captures/BUILD.md-2026-11-29T162447Z` (sha `67180b15…`);
the two renders are in the trace DB (`session_message`); the raw-byte
adjudication is in the script's word diff (the unchanged span carries
"the in-scope documents"); the post-rewrite sha `f240ecab…`
(pre-newline-restore).

### 2026-11-29 — the reflow churn: a one-pass rewrap oscillated through four script versions; the corrective act compounded the churn

**What happened:** the task was a single
pass: reflow scaffold/EXTRACTION.md (the user's manually edited file) to
the AGENTS 120-col wrap. The churn delivered: a capture + convention
measurement; then v1, a whole-rewrap script (the correct model; tested,
never installed); then v2, a "minimal-diff" reflow plus an audit tool
deciding which blocks to rewrap from a first-line-length heuristic (the
wrong model, built from a fear of touching compliant bytes); v2's own
word-stream guard aborted on v2's soft-hyphen bug (hyphen dropped,
space inserted at the soft-break join); on the user's flag ("you are
blinded by the bug") the response was a fallacy essay + v3 — a third
whole-rewrap script, back to v1's model, a second copy; on the user's
second flag ("you are experiencing an incident") the stop. The target
file was untouched throughout (all work on /tmp copies) and the reflow
itself — shell-only, guarded, read before install — completed clean.
Tally of the churn: four script versions + one audit tool + one essay,
for a task that was one rewrap, one read, one install.

**Suspicion:** confusion face (established): the oscillation (right →
wrong → right), the over-engineering (a minimal-diff apparatus for a
uniform target), and — load-bearing — the compounding: the corrective
act emitted the same class of bytes (new deliverables) as the churn it
described; "reconsider" was converted into "produce". Error face
absent as a tool error — the guard's abort was an internal assert, and
it functioned (no corrupted bytes installed). Corruption face absent —
the target file was byte-identical to the user's manual edit until the
shell-only reflow (capture sha 6806106d…, post-install sha
76cd357e…). Root cause: the project's adversarial byte-audit
discipline (captures, guards, versions, whole-checks) imported into a
routine, non-adversarial rewrap; the lens judged the whole from a part
(the audit heuristic) and made the correction produce deliverables
instead of stopping. N=1.

**Reconstruction:**
- Date: 2026-11-29, 19:06 UTC at report time
- Session: `ses_dd78d9099ffeIrNBtrgCZ6z2AO`
- Branch: `pr-reporting` — HEAD `c37df3bc97` (unchanged; working tree
  uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in
  `session_message`)
- Host: `binary/opencode_2.2.5_old` (the only host present; not
  verified with the user this session)
- The scripts at `/tmp/opencode/` (`reflow_extraction.py`,
  `audit_blocks.py`, `reflow_v2.py`, `reflow_v3.py`); the pre-edit
  capture `incidents/captures/EXTRACTION.md-2026-11-29T185103Z`

**Status:** pending

### 2026-11-29 — the design-write + DATA audit turn: a 7-edit, 25-minute
turn spanning a compaction; user-observed reasoning churn and
stray-newline oldStrings

**What happened:** the turn's task was the two directed actions: write
the whole-system design into BUILD's DATA plan section, and audit + fix
the DATA process schema (9 inconsistencies). The submitted edits
(trace DB): seq 845 (21:00:03 — 3 edits: the BUILD design write, the
DATA intro, the DATA whole-system section), seq 864 (21:14:03 — 1: the
old-section deletion), seq 875 (21:14:29 — 1: the incident-slice
rewrite), seq 937 (21:24:40 — 2: the BUILD gate + state). Seven edits;
every one returned a single replacement — no tool error. A compaction
message (seq 886, 21:15:05) sits mid-turn: the turn spanned an
auto-compaction, first edit 21:00:03 → last edit 21:24:40. The in-turn
byte audit (the shell diff against the pre-turn captures) showed only
the intended deltas. The user report (observed in the reasoning
surface, at 21:33): the turn was very long and over-consumed the
context window; the reasoning contained numerous oldString references
carrying stray `\n` and `\n\n\n\n` sequences that do not exist in the
target files; visible hesitation; the strategy changed many times.

**Suspicion:** confusion face (the user-observed churn: the hesitation,
the repeated strategy changes, the oversized turn, the context
over-consumption). Composition candidate: the stray `\n`s in the
in-reasoning oldStrings — the submitted bytes are recoverable from the
trace DB (seq 845 / 864 / 875 / 937) and will show whether the stray
newlines reached the tool input or stayed in the reasoning. Error face
absent in the record (no tool error; all edits landed). Corruption
face not proven: the diff against the pre-turn captures (the
shell-read bytes) shows only the intended deltas. N=1.

**Reconstruction:**
- Date: 2026-11-29; first edit 21:00:03 UTC, the compaction 21:15:05,
  last edit 21:24:40; the user report 21:33:16
- Session: `ses_dd78d9099ffeIrNBtrgCZ6z2AO`
- Branch: `pr-reporting` — HEAD `c37df3bc97` (unchanged; the turn's
  edits uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` — the submitted edit
  bytes at `session_message` seq 845, 864, 875, 937 (all completed);
  the compaction at seq 886
- Host: `binary/opencode_2.2.5_old` (the only host present; not
  verified with the user this session)
- Captures: `incidents/captures/BUILD.md-2026-11-29T210003Z`,
  `incidents/captures/DATA.md-2026-11-29T210003Z` (pre-turn); the
  in-turn diff against them = the intended deltas only

**Status:** pending

### 2026-11-29 — the DATA reflow: the fresh script repeated the list
marker on continuation lines; the word-stream guard aborted it before
install

**What happened:** the task was the reflow of data/DATA.md to the
AGENTS 120-col wrap, shell tools only. A fresh script was written
(`/tmp/opencode/reflow_data.py`, heredoc) with four guards (no tabs;
whole-document word-stream preservation; width ≤ 120; trailing-newline
status). The first run tripped the word-stream guard: the result
carried stray `-` words. Diagnosis (an independent tr-based stream
diff): the script passed `subsequent_indent=marker` to textwrap — the
list marker `- ` was repeated on every continuation line, where the
file's convention (and AGENTS.md's own list renders) indents the
continuation `len(marker)` spaces with no marker repeat. The defective
run's output was preserved (`/tmp/opencode/DATA.diag`); the target was
untouched (the assert aborted before the write). The fix (one line:
`subsequent_indent=' ' * len(marker)`); the second run passed all
guards (198 → 151 lines); an independent battery (tr word-stream diff,
heading / list-marker / backtick / blank-line counts, max width,
trailing bytes) verified the candidate; installed by `cp`; the
installed bytes verified by sha against the candidate and by word
stream against the pre-reflow capture.

**Suspicion:** confusion face — the defective line was composed from
an unverified mental model of the hanging-indent convention, not from
the verified convention in context (AGENTS.md's lists; the file's own
lists). Same class as the 2026-11-27 verification-script entry
(composition from an unverified mental model instead of the
primitive's verified semantics). Error face absent as a tool error —
the guard's abort was an internal assert, and it functioned (no
defective bytes installed). Corruption face absent — the target's
bytes were touched only after the independent verification of the
corrected candidate. N=1.

**Reconstruction:**
- Date: 2026-11-29; capture 21:40:42 UTC; the defective run and the
  fix ~21:45–21:49; the install 21:51 UTC
- Session: `ses_dd78d9099ffeIrNBtrgCZ6z2AO`
- Branch: `pr-reporting` — HEAD `c37df3bc97` (unchanged; data/DATA.md
  modified, uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in
  `session_message`)
- Host: `binary/opencode_2.2.5_old` (the only host present; not
  verified with the user this session)
- Evidence: the pre-reflow capture
  `incidents/captures/DATA.md-2026-11-29T214042Z` (sha `2bf04fdd…`);
  the defective run's output `/tmp/opencode/DATA.diag` (sha
  `0b086526…`); the fixed script `/tmp/opencode/reflow_data.py`;
  the installed sha `d9bba2a6…`

**Status:** pending

### 2026-11-30 — the EXTRACTION DATA slice: process meta (deferral) written into DATA at 3 sites; the end-of-turn
incident evaluation was skipped, so it was neither caught nor logged

**What happened:** in the turn that wrote the EXTRACTION updates (the TERMS field labels, the DATA slice in table
form, the EXTRACTION re-cast, the BUILD plan), the DATA rewrite carried process meta (deferral / debt) into the doc,
against AGENTS ("the documents carry only declarations of their logic; process meta content — logs, deferrals, debt,
history — belongs in BUILD"). The one deferral was stated three times (a DRY violation): the Extraction intro ("…the
scout report is a table; its columns await the LOAD schema"), the scout-report intro ("The mark columns await the LOAD
schema's table design"), and the scout-report table row ("the mark columns (…) — deferred to the LOAD design"). The
user removed all three sites by hand. The end-of-turn incident evaluation was not run: the verification step (hunk
counts, over-120 width) was done and treated as sufficient, so the pollution was neither detected nor logged; the user
had to flag it.

**Suspicion:** confusion face (model-side): the composition drew from a wrong model of what belongs in DATA (the
schema logic) versus BUILD (the process meta / deferral), and the end-of-turn evaluation — the step that is supposed
to surface it — was skipped and replaced by a narrower verification. Error face absent: no tool error; all edits
landed. Corruption face absent: the bytes were as composed; the removal is a user edit, not a silent write. N=1.

**Reconstruction:**
- Date: 2026-11-30; the DATA write in the prior turn (~00:03–00:05 UTC); the user's removal between turns; the
  user's report 00:58 UTC
- Session: `ses_dd78d9099ffeIrNBtrgCZ6z2AO`
- Branch: `pr-reporting` — HEAD `c37df3bc97` (uncommitted)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in `session_message`)
- Host: `binary/opencode_2.2.5_old` (the only host present; not verified with the user this session)
- Captures: `incidents/captures/DATA.md-2026-11-30T000348Z` (pre-write — the three deferral sites are in it; the
  user's current file is clean)

**Status:** pending

### 2026-11-30 — audit turn: three BUG edits composed from the read render failed not-found; the decode absorbed
the render's delimiter into the content's lead (a uniform +1 drift)

**What happened:** the turn ran the pointer audit (every code reference in BUG + TAXONOMY checked against
`dev` @ `885df74024` via `git show`); five files were edited through the harness edit tool. Of the 8 edits to
BUG.md, 3 failed not-found. Each failed oldString spanned a line break and carried the next line's leading
whitespace; the byte audit of the pre-edit capture (`cat -A`) shows the file's lines carry 2 leading spaces
where the copy carried 3. The read render's own delimiter (`NNN: ` — colon + space) was absorbed into the
content's leading run at decode: the boundary is not recoverable by pattern, the model is the only decoder
(RD), and the drift is exactly the width of the delimiter — a uniform +1 run-keeping drift.
Recovery: the error face re-rendered the closest lines in the same ambiguous notation (the missHint,
`edit.ts:238`); the retries used shorter mid-line anchors that sidestep the boundary judgment, and all 3
landed.

**Suspicion:** error face (3 not-found tool errors, the harness's own message; the matcher rejected the
+1-drifted copy at every tier — leading whitespace is outside every tier's tolerance, so the failure was
loud). Confusion face bounded: the diagnosis came from the tool's re-render and the capture, not from churn.
Corruption face absent: the 3 failed edits wrote nothing, and the post-edit byte diff against the captures
shows exactly the intended changes and nothing else. N=1 per failure; the shape (delimiter absorbed into the
lead, +1) matches the run-keeping shape of a uniform +1 drift.

**Reconstruction:**
- Date: 2026-11-30, ~19:25 UTC at report time; the failed edits ~19:07 UTC (the audit's edit batch), the byte
  audit ~19:22 UTC
- Session: `ses_dd2454027ffe233Ka5A1CC21Pv` (the current session)
- Branch: `pr-reporting` — HEAD `34de2d8668` (uncommitted: the reset-build working tree + this turn's edits)
- Trace DB: `~/.local/share/opencode/opencode.db` (the tool spans in `session_message`; the 3 failed
  oldStrings are recoverable from there byte-for-byte)
- Host: `binary/opencode_2.2.5_old` (elected and verified with the user at session start)
- Captures: `incidents/captures/BUG.md-2026-11-30T190106Z` (pre-edit; its lines 144–148 under `cat -A` show the
  2-space lead), plus same-timestamp captures of TERMS.md and TAXONOMY.md, and the BUILD.md captures
  `…183808Z`, `…184930Z`, `…191457Z` (the turn's edit sequence)

**Status:** pending

### 2026-11-30 — reflow turn: the 121-char line-wrap edit was delivered to the model as not-found, while the
persisted record shows a single completed call with the intended patch applied

**What happened:** during the 120-column reflow of BUG.md, the length check caught one 121-char diagram line and
an edit was issued to wrap it (split into two `│` continuation lines). The tool result delivered to the model was
a not-found error (attested in-conversation immediately after the call; the delivered payload itself is not
persisted — see Suspicion). The immediate shell byte-read (`sed -n '14,21p' | cat -A`) showed the file already in
exactly the post-edit state. The turn then re-verified the whole (length check clean; word-stream diff against
the pre-reflow capture shows only structural markers): the reflow is complete and correct on disk.

**Suspicion:** tool-span fidelity / state-machine divergence on the running harness (pre-PR host — the class this
domain exists to catch). The persisted record of the single call is unambiguous success: status=completed,
ERROR=None, result text "Edited bugdef/BUG.md (1 replacement)", metadata patch exactly the intended +2/−1, input
bytes exact (no decode drift). The delivered error text is not persisted in any medium: no error block, no
user-side row, no `session_part` row (0 rows for this session), no `event` row (table empty), no log line (the
provider request body is not logged; the 121-char fragment occurs nowhere in `opencode.log`). The delivered
payload is therefore unrecoverable, and the evidence cannot distinguish "an error was delivered for a successful
call" from "a success was delivered and mis-attested" — but the recorded state machine says success either way,
and the file bytes are correct. Control: failed edits DO persist (the three seq-313 not-founds of the earlier
entry are recorded with status=error and full messages), so the absence of an error record here is informative,
not a non-persistence artifact. N=1.

**Reconstruction:**
- Date: 2026-11-30, the edit at 21:58:57–21:59:00 UTC (DB times 1796075937085 → 1796075940004)
- Session: `ses_dd2454027ffe233Ka5A1CC21Pv` (the current session)
- Branch: `pr-reporting` — HEAD `34de2d8668` (uncommitted working tree)
- Trace DB: `~/.local/share/opencode/opencode.db` — the v2 family (`session_v2`/`session_message`/`session_part`);
  user-confirmed 2026-11-30 that this session runs on the new tables. `session_message` blobs are the only
  storage populated for this session (`session_part` 0 rows, `event` 0 rows, `session_inbox` 0 rows) — the block
  is the single edit in the seq-1157 message; full state dump at `/tmp/opencode/audit/assistant40.json`
- Host: `binary/opencode_2.2.5_old` (pre-PR, elected and verified at session start)
- Captures: `incidents/captures/BUG.md-2026-11-30T215545Z` (pre-reflow; the 121-char line intact),
  `incidents/captures/TAXONOMY.md-2026-11-30T215545Z`

**Status:** pending
