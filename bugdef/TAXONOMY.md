# TAXONOMY — the bug's categorisation

The abstraction language over BUG — how a grouping observed in the data points back to a code line. The codes carry
attribution through every descending domain.

## The units (roots) — dev

| code | unit | site(s) | the defective contract surface |
|---|---|---|---|
| GS | grep spawn (carry + join) | `ripgrep.ts:246-249,247-248,268`; `grep.ts:54,61` | the grep rendering's row bytes: the file's own terminator carried through, a second added by the join |
| RD | read delimiter | `read.ts:286,288,290` | the read rendering's prefix: a space delimiter in the content's own character class |
| GD | grep delimiter | `grep.ts:54,80` | the grep preview's prefix: the same ambiguity, a second producer |
| RS | read terminator split | `read.ts:286-290`; `read-filesystem.ts:296-298` | the read contract's two paths rendering the same CRLF file differently; CR-only collapses |
| MT | the matcher | `edit.ts:49-54,56-64,66-102,79,89,105-110,118-125,164-187,183-186,306-309,311-316` | the edit's contract: three tiers; the trimEnd mask (drop/accept); contentEnd; line-anchoring; the bypass's second contract; the verbatim splice |
| VC | voice | `edit.ts:275,300,332,337,343-344,361`; `read.ts:26,49,279,292`; `grep.ts:80` | the voice: the four-way variance, the `\r` teaching ×2, the prose-without-inverse shapes, the non-DRY pairs |
| MH | missHint | `edit.ts:199-241` (inclusion `:202`, vote key `:204`, re-render `:238`) | the hint's contract: the recovery path re-renders in the same ambiguous notation; two lenient surfaces, each more lenient than every tier |

RD/GD/MH are one pattern (the space-delimited prefix) at three sites — a family; each site is an independent root
because each is an independent code line.

## Variants (the computed input split)

| variant | input | spawned bytes | typical outcome |
|---|---|---|---|
| GS-LF | LF file | `\n\n` between previews; a trailing `\n` after the last | not-found (wrong-region edit per the GS artifact entry's branch) |
| GS-CRLF | CRLF file | the artifact + a `\r` at the end of each previewed content line | the stray `\r` lands (the MT match × write pair); the re-read re-illusions it |
| GS-CR | CR-only file | the whole file as one line carrying `\r` bytes as content | the `\r` bytes land as content (the MT match × write pair) |
| GS-TRUNC | a row > `MAX_LINE_CHARS` | a single-terminated row (the terminator falls off the cut); a literal `...` appended | not-found if copied |

The four rows are closed by computation: the contract input is the file's endings and the row-length cut, both
pre-model facts. What depends on the model's copy is symptom-side, not a variant. The other units' variant sets are
closed by their contracts and stand empty until the proof is presented through the process.

## The symptom vocabulary

The symptom level is open and grows with the data: a grouping earns a code by recurrence and proof through the
process, and a code extends the unit system — a 2-letter code for a unit-level grouping, a dash-postfix for a
variant-level one — never a parallel system.
