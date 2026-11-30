# BUG — the bug definition (pre-PR state)

**Gate:** the bug is read with its categorisation: TAXONOMY (this directory).

The object of the study, in the pre-PR state only. Every stage of the reproduction reads this before anything else: the
bug is what the corpus reproduces, and no stage's work is meaningful without it.

## The chain

The chain is bimodal: everything above the functional boundary is computed (closed, enumerable, fact); everything below
is observed (open, discovered in the data).

```
UNIT  (closed — the set is fixed by the code; pre-PR it is frozen)
  │   a unit of the pre-PR harness (a root is a unit whose contract is defective). 2-letter code; the code anchor(s)
  │   in dev
  ▼
VARIANT  (closed per unit)
  │   UNIT-COND; a computed split of the unit's contract input (file/request properties, pre-model)
  ▼
══ FUNCTIONAL BOUNDARY ══  the producer ↔ consumer contact surface, the model between. Not a level.
  │   in:  the rendering (the producer's voice)
  │   out: the model's copy (oldString / newString) — stochastic
  ▼
SYMPTOM  (open — grows with the data)
  │   codes earned by recurrence and proof through the process
```

ATTRIBUTION: symptom ⇝ {(unit, variant)} — many-to-many.

Closed-top, open-bottom: the inverse shape of a classifier. A new grouping earns a code when it recurs by proof through
the process. A full trace reads left to right.

## Scope

The bug is a complex interrelationship between a number of catalysts and code errors.

Code and sites: the unit and site columns of TAXONOMY (the single source of truth; paths relative to `packages/core/src`
at the pre-PR pin). The entries below are keyed by unit code; the intra-unit defect sub-aspects keep their letters
((a)…(f)) as anchors.

### Catalysts — ambiguous serialization (the producers hand the model a boundary it cannot decode)

- **RD · the read line render.** `read` renders each text line `NNN: <line>` (the whole-file path splits raw on `\n` and
  renders it per line). The space delimiter is the *same character class* as the content's leading whitespace: the
  prefix/content boundary is not recoverable by pattern, and the model is the only decoder (no code parses the prefix).
  The read description states the shape in prose ("as `<line>: <content>`") with no executable inverse rule. [code]
  **[population]** gravity of the failure: in the measured population of failing sessions, every error row is a uniform
  +1 indent drift of the model's copy lines against the file's lines — a run-keeping shape (the +1 is the delimiter's
  width) this render produces.

- **GD · the grep preview render.** `grep` renders each preview `  Line N: <text>` — the same ambiguity class, a second
  producer over the same content bytes. The description promises "line previews" — no format stated, no decode rule.
  [code]

### Spawned bytes — the grep row pipeline

- **GS · the terminator in the row bytes.** ripgrep's `lines.text` carries the line's own terminator; observed on rg
  15.2.0: CRLF file → `"…\r\n"`, LF file → `"…\n"`, CR-only file → the *entire file as one line*
  (`"alpha\rbravo\rcharlie\r"`). Grep renders the row verbatim and joins rows on `\n`: every preview line is
  double-terminated — its own terminator plus the join's. A fourth split (GS-TRUNC): a row exceeding `MAX_LINE_CHARS` is
  character-sliced and re-encoded, then a literal `...` appended — the terminator can fall off the cut (a
  single-terminated row, no blank-line artifact), and the ellipsis is a spawned byte that is not in the file. [code]
  [code + observed on system rg 15.2.0; the running host is confirmed pre-PR]

- **GS · the artifact on every variant, and the stray blank line as a spawned byte.** Every preview line is followed by
  a blank line (row terminator + join's `\n`) and the output ends with a trailing empty line; no stable parseable form
  exists. The stray blank line is *inside the model's copy*: a model assembling a multi-line `oldString` from
  consecutive previews cannot attribute it (file content vs render artifact — nothing on the surface says). Outcome
  branches on the pre-PR trailing tier (`findLineOccurrences`; code-traced): the blank included and the file's lines
  adjacent → hard not-found (the matcher rejects); the same content pair present elsewhere with a real blank between → a
  wrong-region edit: it completes without an error and the file's bytes change; the file has exactly one real blank
  between them → attribution irrecoverable in either direction. [code; the model's stochastic inclusion is inference —
  the render fact stands on its own]

- **GS · the variant split on file endings — one splice, different spawned bytes.** GS-LF: the blank-line artifact
  only; no foreign byte inside the previewed content. GS-CRLF: the artifact *plus* `\r` at the end of the previewed
  content — the stray-terminator trajectory (the stray line-ending byte). GS-CR: the artifact *plus* the whole file
  degrading to one preview line carrying `\r` bytes as content. "The LF variant is benign" does not hold: the artifact
  and the delimiter ambiguity (RD/GD) are variant-independent; the LF variant's spawn simply lacks the masked byte.
  [observed; see the GS terminator entry]

### Code errors — the matcher engine (the 3-tier design, pre-PR)

- **MT · the three-tier matcher.** exact → typographic one-to-one (`normalizeForMatch`; the one-to-one mapping is what
  preserves offsets) → trailing line-anchored tier (`findLineOccurrences`). The defects below are structural — they
  name the design rather than a single line:

  - (a) **the `trimEnd` mask**: the trailing tier compares lines via `normalizeForMatch(text.trimEnd())`. Two
    directions — (i) **drop**: the file carries trailing whitespace, the model's re-typed copy does not → the match
    passes → the splice writes the model's bytes → the file's trailing whitespace is deleted without an error (the
    headline of #62211); (ii) **accept**: the model carries a byte the file lacks (stray `\r`, spaces) → the match
    passes → the model's byte lands. Direction (ii) is the trajectory on which the CRLF/CR spawns landed unobserved
    (the GS variant entry): pre-PR, the leak never surfaced as an error — nothing in the loop signalled it.
  - (b) **`contentEnd`**: a lone `\r` is excluded from the region end while the comparison absorbs it — one mechanism,
    two inconsistent halves; in the LF view it governs only the lone-CR line class.
  - (c) **tab↔space and internal space-run tolerance are structurally inexpressible**: `normalizeForMatch` never
    touches `\t`; the trailing tier compares runs verbatim.
  - (d) **mid-line regions exist only on the exact/typographic axis**: the typographic tier is a plain substring search
    over one-to-one normalized text; whitespace drift cannot be offset-mapped (collapse is not length-preserving), and
    the trailing tier is line-anchored.
  - (e) **`replaceAll` replaces only the winning tier's occurrences**: whitespace-variant twins found only in a lower
    tier survive.
  - (f) **the edit's contract has two deviations.** The matcher's own doc: "Matches against the LF view Read shows the
    model." (i) The mask (a) accepts bytes outside that view's whitespace contract; (ii) the `endingsOnly` bypass
    raw-searches `source` — a second, coexisting contract. Derived observation (inference, N=1): `x\r\ny` → `x\ny` on an
    LF file yields not-found, where the contract would say no-op.

  [code throughout]

- **MT · the match × write defect pair.** The splice writes the model's line bytes verbatim — only the region's line
  *endings* are re-attached (`withRegionEndings` and the replace closure of `matchView`). The mask's accepted bytes
  ((a)-ii) are the bytes that land; its dropped bytes ((a)-i) are the file's trailing whitespace that dies. Both sides
  are necessary for the file-byte change. [code]

  Traced downstream (the pre-PR functions, observed): when the region's *last* line carries a spawn byte (the GS-CRLF
  variant), the verbatim write places it adjacent to the file's own terminator — `contentEnd` ((b)) excludes the
  terminator from the region, and `withRegionEndings` re-attaches endings to every line but the last — landing a doubled
  terminator (`\r` on the `\r\n`): `…content\r` → `…edited\r\r\n…`. Three surfaces conceal the result, each
  independently: the endings census (`lineEnding`) counts the `\r\n` pair, so the file reports as plain CRLF; the paged
  re-read strips exactly one trailing `\r` and renders the original stray byte — the pre-edit illusion; and the mask's
  `trimEnd` re-accepts the doubled line as cleanly as a clean one, so every retry re-writes, re-lands, and re-illusions.
  The verification ("an audit that knows to look") is a file audit for `\r\r\n`. [code; the trace is observed on the
  pre-PR functions]

### Code errors — the read side

- **RS · the CRLF rendering split.** The whole-file path splits raw on `\n` and keeps the `\r` per line; the paged path
  strips it. The same CRLF file renders differently on its own two paths; the file header carries no ending-style
  signal. CR-only files render as one line on both paths. [code]

### Voice — the pre-PR state of the model-facing strings

- **VC.** (a) The edit description frames matching as "finding and replacing **exact** text"; teaches the `\r`
  operation ("To change line endings themselves…"); blesses the mask's workaround ("… retries while ignoring … then
  trailing whitespace on each line"); and states the prefix only as "such as `1: `" — a shape without an inverse rule.
  (b) **Four-way variance** the model experiences: the description's tolerance ↔ the not-found error "It must match
  exactly, including whitespace and indentation" ↔ hint behaviour ↔ matcher behaviour — the recovery signal is
  unreliable. (c) The non-endings no-op message also teaches `\r` — a second teaching site. (d) **Not DRY**: "Unable to
  edit" duplicated (two error paths); read's truncation marker duplicated (both render paths); read's `limit`
  annotation hardcodes "2000" where the cap is `MAX_READ_LINES`. (e) **Three producers, three prose-without-inverse
  shapes**: read, grep, edit's prefix clause. [code]

### Amplifier

- **MH · `missHint`.** Re-renders the closest lines in the *same ambiguous* `NNN: ` notation — the recovery path is a
  second decode event of the same class as the failure. Its vote key collapses every whitespace run, including tabs and
  `\r` — more lenient than every matcher tier (the typographic tier is one-to-one; the trailing tier compares runs
  verbatim) — the hint can vote lines the matcher can never accept. A second lenient surface in the same function: the
  "already applied" check fires on a whole-string inclusion under the typographic tier's normalization — again more
  lenient than every matcher tier. [code] [code; "structural contributor to the retry loop" = inference, N=1]

### The interrelationship — how the parts combine

The failure is born in the composition event — the model's decode of a render into the model's copy. The code decides
only the outcome:

1. The catalysts (RD, GD) make the decode ambiguous on every variant and every file.
2. The GS spawns add bytes the model cannot attribute — the stray blank line on every variant; `\r` on the CRLF and CR
   variants.
3. The mask (MT (a)) converts the accept direction into concealment — the CRLF/CR spawns never surface as errors pre-PR
   — and the drop direction into deletion without an error (#62211).
4. The splice (MT) writes the accepted bytes; the read split (RS) widens the gap between the model's believed bytes and
   the file's.
5. The voice variance (VC) and the hint (MH) shape the recovery: the retry re-quotes through the same ambiguous render —
   the failure compounds across retries (in the measured population the retries run into control-loop sequences — the
   probe ladder, the shell escape).

A realization's outcome is a property of that realization, not a separate bug. One interrelationship, many outcomes.
