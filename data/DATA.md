# DATA — the database API

user note: This is a reminder that DATA must also accomodate: PRODUCTION interim analysis + INCIDENT report data - TBD later

## The database

`data.sqlite` (this directory).

| table | owner | content |
|---|---|---|
| `clue` | clues.py | the ACTIVE net: one row per pattern; a clue is a name with >=1 pattern |
| `trashcan` | clues.py | DEAD clues: trashed by the director. Never matched, never fielded; the audit's record |
| `cand` | miner.py | per part: ptr (fetch key), store, sid, term_total, clues (names matched), raw_cr (reference) |
| `cand_clue` | miner.py | per (part, clue) occurrence count |
| `mandate` | report.py | the director's hypothesis per scout, set before dispatch |
| `fieldkey` | field.py | the [n] -> ptr hinge per scout; director-only |
| `report` | report.py | one row per examined part: key, ptr, cls, label, reason, quote |
| `report_note` | report.py | the report's prose sections (scout and director notes) |
| `instances` | verify.py | the verified seed: key, ptr, face (error / corruption), note. The load's population |

## Methodology

Source: `~/.local/share/opencode/opencode.db`, read-only. Two stores,
split by time, not by agent: assistant content in `session_message`
(`type:"reasoning"|"text"|"tool"`), and `session_part`.

- `python3 clues.py init` — seed the active clue set from
  `genesis-clues.json` (the hand-designed 87); refuses if the net is
  seeded (`--force` reseeds).
- `python3 clues.py add NAME GRP TIER PATTERN...` — add a clue (director).
- `python3 clues.py trash NAME [note]` — move a clue to the trashcan (director).
- `python3 clues.py list` — the active set + the trashcan.
- `python3 miner.py` — mine the active clue set over the live DB;
  rebuild cand / cand_clue; write the census to `mine.out`.
- `python3 field.py build ID [--clue NAME]... [--count N] [--window
  CHARS] [--seed N]` — the round field: `ID-mech.txt` +
  `ID-samples.txt` + the fieldkey rows.
- `python3 field.py build ID --per-group N` — stratified sample: N
  parts per clue group (each part assigned to the group with the most
  clue occurrences in it; ties: first group alphabetically), instead of
  a uniform random count.
- `python3 field.py build ID --instances FACE|all` — the sample source
  is the instances table, not the mine.
- `python3 field.py build ID --context` — per-sample mechanical
  context: the preceding user turn, the next tool event (name, input
  summary), and its result (status + error message or success text),
  each windowed (`--ctx-window CHARS`, default 400).
- `python3 report.py mandate ID TEXT` — set the round's mandate.
- The scout's report file is compact JSON lines (one per instance /
  note); `python3 report.py load ID FILE` folds them into the channel;
  `python3 report.py show [ID]` reads them.
- `python3 report.py note ID SECTION TEXT` — a director-authored note row.
- `python3 verify.py show ID [CLS ...]` — the director's evidence per
  marked row: preceding user turn, next tool event, its result
  (default: the realized marks signal / error / corruption).
- `python3 verify.py accept ID FACE KEY...` — accept marked rows into
  instances (the verified seed). `python3 verify.py list` — the seed.

Population: every model-generated text part in which >=1 active clue
matched. The mine only finds, tags, and counts.

## The report row format

The loader validates cls against the union (signal / noise / error /
corruption) and is round-agnostic.

Instance line:
`{"key": n, "cls": "...", "label": "...", "reason": "...", "quote": "..."}`

- cls — the part-side decision.
- label — required on noise rows; a free-form string beyond that.
- reason — stored as given.
- quote — stored as given.

Note line:
`{"note": "section", "text": "..."}` — the report's prose sections.
