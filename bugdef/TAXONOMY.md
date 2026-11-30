# TAXONOMY — the bug's categorisation

The abstraction language over BUG — how a grouping observed in the data
points back to a code line. The codes carry attribution through every
descending domain.

## The units (roots) — dev

| code | unit | site(s) | the defective contract surface | BD |
|---|---|---|---|---|
| GS | grep spawn (carry + join) | `ripgrep.ts:246-249,268`; `grep.ts:61` | the grep rendering's row bytes: the file's own terminator carried through, a second added by the join | BD-3/4 |
| RD | read delimiter | `read.ts:290` | the read rendering's prefix: a space delimiter in the content's own character class | BD-1 |
| GD | grep delimiter | `grep.ts:54` | the grep preview's prefix: the same ambiguity, a second producer | BD-2 |
| RS | read terminator split | `read.ts:285-290` vs `read-filesystem.ts:298` | the read contract's two paths rendering the same CRLF file differently; CR-only collapses | BD-8 |
| MT | the matcher | `edit.ts:49-55,56-63,66-95,79,89,118-125,164-188,306-309,311` | the edit's contract: three tiers; the trimEnd mask (drop/accept); contentEnd; line-anchoring; the bypass's second contract; the verbatim splice | BD-6/7 |
| VC | voice | `edit.ts:275,300,332,337,343-344,361`; `read.ts:26,49,279,292`; `grep.ts:80` | the voice: the four-way variance, the `\r` teaching ×2, the prose-without-inverse shapes, the non-DRY pairs | BD-9 |
| MH | missHint | `edit.ts:199-241` (inclusion `:202`, vote key `:204`, re-render `:238`) | the hint's contract: the recovery path re-renders in the same ambiguous notation; two lenient surfaces, each more lenient than every tier | BD-10 |

RD/GD/MH are one pattern (the space-delimited prefix) at three sites — a
family; each site is an independent root because each is an independent
code line.

## GS variants (the computed input split)

| variant | input | spawned bytes | symptom | typical outcome |
|---|---|---|---|---|
| GS-LF | LF file | `\n\n` between previews; a trailing `\n` after the last | S-SP0 (phantom blank) | not-found (wrong-region edit per BD-4's branch) |
| GS-CRLF | CRLF file | the artifact + a `\r` at the end of each previewed content line | A8 (stray `\r`) or S-SP0 | the stray `\r` lands (BD-7); the re-read re-illusions it |
| GS-CR | CR-only file | the whole file as one line carrying `\r` bytes as content | A8 (interior) or degenerate | the `\r` bytes land as content (BD-7) |
| GS-TRUNC | a row > `MAX_LINE_CHARS` | a single-terminated row (the terminator falls off the cut); a literal `...` appended | the ellipsis as a spawned byte | not-found if copied |

The other units' variants are enumerated as their symptoms get attributed
(RS: path × endings; MT: mask direction; the delimiter units: tab/space
context); a variant MUST NOT be invented ahead of attribution.

## The coded vocabulary — the variance catalogue (closed set)

- **A. Copy drifts (8)** — the shape of the model's copy (oldString)
  difference from the file bytes: A1 re-typed indent at a different depth
  · A2 indent converted, tab ↔ space · A3 trailing whitespace dropped or
  added · A4 internal run collapsed · A5 typographic normalisation ·
  A6 multi-line span, one line off · A7 incomplete prefix strip ·
  A8 the stray line-ending byte.
- **B. Recovery responses (7)** — one per distinct failure message the
  voice sends: B1 retry with corrected bytes (decoded from the hint
  lines) · B2 refresh re-read · B3 re-grep · B4 widen the oldString with
  context · B5 switch to replaceAll · B6 fall back to write · B7 abort and
  report (the never-wrong-region tail).
- **C. Proactive moves (8)** — one per directed edge of the tool graph:
  read→edit · grep→edit · read→write · grep→write · write→edit · edit→read
  · edit→grep · write→read/grep.
- **D. Self-recovery loops (2)** — the tool's own failure message steers a
  same-tool retry: D1 path recovery · D2 pattern recovery.

### The pre-PR observation, re-keyed

| pre-PR mode | catalogue code | the variant note |
|---|---|---|
| M1 (uniform +1) | A1 | run-keeping — the +1 is the delimiter's width (RD/GD) |
| M1 (uniform +2) | A1 | convention-import (VC context) |
| M3 (col-0 sent at 1sp) | A1 | the separator read as the lead |
| M5 (mixed per-line +1/0) | A1 | per-line decode selection |
| M6 (tab in a space doc) | A2 | — |
| M11 (trailing-whitespace delta) | A3 | the direction is the mask's: drop / accept |
| M4 (prefix carried as content) | A7 | — |
| A8 (stray `\r`) | A8 | — |

### Open supplements (the catalogue's gaps; codes earned by recurrence)

- **S-SP0** — the phantom blank (a GS spawn): a blank sent where the file
  has none, and the inverse (M7a). Outside the A set: A3 is trailing
  whitespace, not a line.
- **S-LDC** — a carried line's lead changed old→new, copying the
  sibling's lead (M10). Outside the A set: the A codes are oldString
  drift; this is newString corruption.
- **S-WR1** — re-wrap breaks at the file's boundary + 1, the tail word
  stranded (the self-episode).
- **Q-LAD / Q-ESC / Q-DTB** — the control-loop sequences observed in the
  population (the probe ladder, the shell escape, the doubt tail; M8/M9):
  outside the closed B/C/D set; the open half.

Census terms (measurement boundaries, not symptoms): NE = no recovery
surface; UNCL = no sent line aligns an echo line (the mechanical floor
the stale-content judgment splits).
