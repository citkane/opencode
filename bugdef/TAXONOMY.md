# TAXONOMY — the bug's categorisation

The mental model over `BUG.md`'s facts. The facts (mechanisms, line anchors, byte shapes) live
in `BUG.md`, tagged BD-n; this file is the abstraction language — how a grouping observed in the
data points back to a line in the code. The codes carry attribution and are safe to carry through
every descending domain into database columns and code identifiers.

## The chain

The chain is bimodal: everything above the model seam is computed (closed, enumerable, fact);
everything below is observed (open, discovered in the data).

    ROOT  (closed — the set is fixed by the code; pre-PR it is frozen)
      │   2-letter mnemonic; the code anchor(s) in dev; a mechanism
      ▼
    VARIANT  (closed per root)
      │   ROOT-COND; a computed split of the input space (file/request properties, pre-model)
      ▼
    ══ MODEL SEAM ══  — the composition event. Not a level.
      │   in:  the rendered view (the RD/GD/RS output, the VC strings)
      │   out: the sent span (oldString / newString) — stochastic
      ▼
    SYMPTOM  (open — grows with the data)
      │   S-*: the sent span's byte shape (atomic)   Q-*: failure sequence (compound)
      │   bounded to the model's input side: what was sent, relative to render/file
      ▼
    FACE  — a projection, not a level
          face = f(symptom, file bytes, matcher state) ∈ { error, corruption, concealed }
          (BUG.md's canonical set; the other documents conform)

ATTRIBUTION: symptom ⇝ {(root, variant)} — many-to-many; the join that lets a data grouping
point back to a code line. A symptom need not resolve to one line.

Closed-top, open-bottom: the inverse shape of a classifier — because the symptom side cannot
know how many there will be. A new grouping earns a code when it recurs (the scout loop's
promotion rule). A full trace reads left to right: `GS-CRLF → S-RCR → concealed`.

## The roots (dev)

| code | root | site(s) | class | mechanism | BD |
|---|---|---|---|---|---|
| GS | grep spawn (carry + join) | `ripgrep.ts:246-249,268`; `grep.ts:61` | spawn | the row bytes carry the file's own terminator; the join adds a second | BD-3/4 |
| RD | read delimiter | `read.ts:290` | bad design | `NNN: ` — the space delimiter in the content's own character class | BD-1 |
| GD | grep delimiter | `grep.ts:54` | bad design | `  Line N: ` — same ambiguity, a second producer | BD-2 |
| RS | read terminator split | `read.ts:285-290` vs `read-filesystem.ts:298` | bad design | the same CRLF file renders differently on its own two paths; CR-only collapses | BD-8 |
| MT | the matcher | `edit.ts:49-55,56-63,66-95,79,89,118-125,164-188,306-309,311` | domain | three tiers; the trimEnd mask (drop/accept); contentEnd; line-anchoring; the bypass's second match space; the verbatim splice | BD-6/7 |
| VC | voice | `edit.ts:275,300,332,337,343-344,361`; `read.ts:26,49,279,292`; `grep.ts:80` | domain | the model-facing strings: the four-way variance, the `\r` teaching ×2, the prose-without-inverse shapes, the non-DRY pairs | BD-9 |
| MH | missHint | `edit.ts:199-241` (inclusion `:202`, vote key `:204`, re-render `:238`) | bad design + amplifier | the recovery path re-renders in the same ambiguous notation; two lenient surfaces, each more lenient than every tier | BD-10 |

RD/GD/MH are one pattern (the space-delimited prefix) at three sites — a family; each site is an
independent root because each is an independent code line a fix touches.

## GS variants (the computed input split)

| variant | input | spawned bytes | sent-span symptom | typical face |
|---|---|---|---|---|
| GS-LF | LF file | `\n\n` between previews; a trailing `\n` after the last | S-SP0 (phantom blank) | error (corruption per BD-4's branch) |
| GS-CRLF | CRLF file | the artifact + a `\r` at the end of each previewed content line | S-RCR (stray `\r`) or S-SP0 | concealed |
| GS-CR | CR-only file | the whole file as one line carrying `\r` bytes as content | S-RCR (interior) or degenerate | concealed |
| GS-TRUNC | a row > `MAX_LINE_CHARS` | a single-terminated row (the terminator falls off the cut); a literal `...` appended | the ellipsis as a spawned byte | error if copied |

The other roots' variants are enumerated as their symptoms get attributed (RS: path × endings;
MT: mask direction; the delimiter roots: tab/space context) — no variant is invented ahead of
attribution.

## Traced chain — GS-CRLF (A8, byte-exact, the pre-PR functions, observed)

    file before:  "alpha\r\ncontent\r\nbravo\r\n"
    model sends:  oldString "content\r"  →  newString "edited\r"
    tier cascade: exact 0, typographic 0, trailing 1   (the mask, edit.ts:89, is the only \r-tolerant tier)
    region:       "content"            (contentEnd ends the region before the file's own \r\n)
    replacement:  "edited\r"           (verbatim; withRegionEndings re-attaches endings to all lines but the last)
    file after:   "alpha\r\nedited\r\r\nbravo\r\n"      ← the doubled terminator: a \r on the \r\n

Three surfaces conceal the result, each independently:

- the endings census (`lineEnding`, `edit.ts:105-110`) counts the `\r\n` pair — the file reports as
  plain CRLF; an endings-only edit treats the doubled line as a normal one.
- the paged re-read strips exactly one trailing `\r` (`read-filesystem.ts:298`) — it renders the
  original stray byte: the pre-edit illusion. (The whole-file path renders `edited\r\r` — both bytes.)
- the mask's `trimEnd` re-accepts the doubled line as cleanly as a clean one — every retry
  re-writes, re-lands, re-illusions. The corruption is stable under the mechanism that created it.

The A8 verification ("an audit that knows to look") is a file audit for `\r\r\n`.

## Traced chain — GS-LF (the twin)

    row byte:  "  Line 3: content-a\n"   (the row's own \n, ripgrep.ts:246-249)
    joined:    row + "\n" + next row     (grep.ts:61)
               → \n\n between consecutive previews: a phantom blank, no foreign byte inside any line

- included in the sent span → S-SP0; `findLineOccurrences` requires an exact line count
  (`edit.ts:85`) — the extra line kills the candidate → face error.
- corruption only via BD-4's branch: the same content pair present elsewhere with a real blank
  between → a wrong-region edit; exactly one real blank between them → attribution irrecoverable
  in either direction.
- the two variants are one root's projections: the in-line stray byte (CRLF) is absorbed by the
  mask; the extra line (LF) is not. LF is mostly error-face; CRLF is the concealed one.

## Symptoms — the current set (open; carried from REASONING's mode table; grows with the data)

Atomic (the sent span's byte shape):

| code | shape | attribution | face |
|---|---|---|---|
| S-DR1 | a uniform +1 on every aligned line (run-keeping — the delimiter's width) | RD/GD | error |
| S-DR2 | a uniform +2 (convention-import) | RD/GD + VC context | error |
| S-C01 | a col-0 line sent at 1sp (the separator read as the lead) | RD/GD | error |
| S-DRM | mixed per-line +1/0 (per-line decode selection) | RD/GD | error |
| S-TBS | a tab line in a space-indented document | RD/GD | error |
| S-BAR | a line carries `NNN: ` as content | RD/GD/MH | error |
| S-SP0 | the phantom blank included; a blank sent where the file has none (and the inverse) | GS-LF (also GS-CRLF) | error, or corruption (BD-4) |
| S-TWD | a trailing-whitespace delta — the file's bytes dropped | MT (mask drop) | corruption |
| S-TWA | a trailing-whitespace delta — the model's bytes landed | MT (mask accept) | corruption |
| S-RCR | a stray `\r` in the sent span | GS-CRLF / GS-CR (masked by MT accept) | concealed (pre-PR) |
| S-LDC | a carried line's lead changed old→new (copied the sibling's lead) | RD/GD | corruption |
| S-WR1 | re-wrap breaks at the file's boundary + 1, the tail word stranded | GS-LF + RD | corruption |

Compound (failure sequences — the tail. A sequence follows a realization; its face is the
triggering one, and the sequence itself is not a face):

| code | shape | attribution |
|---|---|---|
| Q-LAD | the probe ladder after error (every rung is a new composition event) | MH + MT |
| Q-ESC | the preemptive shell escape (the audit allowlist composed from the same ambiguous read) | MH + VC |
| Q-DTB | the doubt tail (hesitation vocabulary across retries; the reaction can land at range) | MH + GS |

Census terms (measurement boundaries, not symptoms): NE = no recovery surface; UNCL = no sent
line aligns an echo line (the mechanical floor the stale-content judgment splits).

## What this is not

- Not a classifier: attribution is many-to-many; a symptom need not resolve to one code line.
- Not facts: every mechanism claim is in `BUG.md` (BD-n); the codes here name, they do not describe.
- Never the reasoning: the symptom side stops at the sent span — what was sent, not why.
