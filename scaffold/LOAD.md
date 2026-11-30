# Load (the instance table)

One row per trace — queryable, portable, durable. The minimal reproduction is read out of it.

| column | what it is | what it feeds |
|---|---|---|
| `class` | canonical class (task shape × pattern) — a narrowing of a director mandate | the query key (the scenario) |
| `ptr` | the anchor part / edit event | row identity, audit |
| `task` | the preceding user turn | becomes the prompt |
| `buildup` | the reasoning leading into the edit | document shape, pattern |
| `old` / `new` | the sent oldString / newString | the fixture document is built from these |
| `face` | error / confusion / clean (clean = no face) — derived from the trace's evidence; corruption is not a load value — its evidence is the file, proven only by INCIDENT | query key, the controlled prediction |
| `tail` | the parts after the edit (reaction, escape, retry) | the trace — the story |
| `bd` | the BD-n anchor | the trace to code |

The query is the reproduction interface:

`SELECT task, buildup, old, new, tail … WHERE class=… AND face=… LIMIT 10`

→ read the traces → write the document + prompt. Measurement has no place in the table: if a run fires, the DB captured
everything; measurement is a trivial post-hoc extraction.

- **Robustness.** The key is (class × face) and face is derived: a corruption realization carries no error event —
  its face is clean or confusion, and the load row exists either way; the class carries the file-damage
  expectation, and the proof is the post-run byte audit (INCIDENT). The build-up and tail are stored: the
  reproduction carries the story, not just the failure point.
- **Portability.** The trace is the opencode harness's event model — the same code in any DB, any model, any language. The
  clues are this corpus's model-phrasing and do not port; the load never uses them.

## Open calls

- **Row grain.** One row = the full trace, or one row = the edit event with the trace retrieved by join.
- **Class authorship.** The director authors the canonical class set from the mandates; the scout only marks signal /
  pattern and never assigns a class.

