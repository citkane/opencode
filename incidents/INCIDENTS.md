# INCIDENTS — the incident protocol

**Gate:** the entries are data for the analysis.

## The workflow

- The byte capture — at the start of any turn that will contain an edit: save a copy of the target file.
- The edit — the harness's built-in file tools; the bug fires only there. Shell tools carry the
  byte-level acts — the capture, the read-back, the audit.
- Capture — at the end of the turn in which an incident happens, when the evaluation flags a suspected
  incident: record the entry (what happened, the reconstruction); status pending.
- Analysis — when requested, the analyst takes a pending entry and resolves it; the result is committed
  with its status.

### The byte capture

The corruption face is provable at the byte level only — the opencode database
cannot give file bytes, so no other document can prove it. The copy — one per target file — is saved in
`incidents/captures/`, named after the target's path and the capture time; the post-edit bytes are the
live file, read back with shell tools. The entry references the copy. Bytes read during the incident are
not evidence. ONLY bytes read using shell tools can be trusted.

### The evaluation

At the end of each turn, consider the fallacy and answer:

- "Did I perform an edit since the user's last prompt?"
- "Did a tool error occur while editing?"
- "Was I confused during editing or verification?"
- "Where there any strange `\n` chars embedded in words, or dangling `\n` chars at unexpected lengths in `oldString`s?"
- "Did I encounter enexpected blank lines?"
- "If I wrote a bad script, WHY did I write it?"

A positive answer is a suspected incident; the task is only to record the entry.

### The analysis


## The faces

The known faces are declared in TERMS (error / confusion / corruption); the set is open —
a new face is accommodated by declaring it. An incident may carry more than one face (the faces are
related); the analysis records the set.

- *Error* — a tool call returns an error; the harness's error message is in the tool result — the face the
  model sees directly.
- *Confusion* — the model churns — reasons, retries, and resolves via shell (a fallback to shell tools).
  The bug blurs the harness's own surfaces (reads, rendered output, reloads), so this is the face the
  model sees and believes — the model's confusion is the signal.
- *Corruption* — the file's bytes changed without an error. Invisible to the model — only the byte audit
  sees it; proven only by the file's bytes captured before/after.

## The opencode DB

The DB's shape and the tool-span location are in DATA — Methodology (the reconstruction note).

