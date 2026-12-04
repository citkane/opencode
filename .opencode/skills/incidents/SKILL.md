---
name: incidents
description: Handles build session incident reporting and investigations.
---
The API is declared in `data/API.md`.
This skill uses the reasoning skill and the data skill.
BUG is essential reading, and MUST be understood.

## Purpose
The process of the build runs in the buggy harness, so capturing in-process bug manifestations is
valuable data for analysis.

## At the start of a turn
Determine of the turn will include an edit to a file. If not - proceed with no further incidents related action.

### The byte capture
Save a copy of all files targeted for edits to `<repo>/incidents/captures/`, named after the target's path and the
capture time. This is the only source for identifying the corruption face, the opencode DB does not record it. 

## Before yielding to the user
Remember that the bug is present in the harness tools that you are using, so ONLY the shell tool can be trusted at the
byte level. Ask yourself:

- "Did I perform an edit since the user's last prompt?"
- "Did a tool error occur while editing?"
- "Did I get confused during editing or its verification?"
- "Were there any strange `\n` chars embedded, or dangling `\n` chars at unexpected lengths in `oldString`s?"
- "Did I encounter unexpected blank lines?"

If any answer true, consider the fallacy and ask:
- "If I wrote a bad script, WHY did I write it?"
- "Could there be a root cause that relates to the bug?"

If a bug involvement is suspected, then the incident must be reported.

## Reporting an incident
Evaluate all the data that the API endpoint requires, then:
`incidents.save_report -> reasoning.write_snippet`

The incident must be fully re-constructable from the report in a later investigation.

## Investigating a report
`incidents.fetch_report`

The known faces are declared in TERMS; the set is open — a new face is accommodated by declaring it. An incident may
carry more than one face (the faces are related); the analysis records the set.

First - ponder the fallacy in context of BUG, then proceed.

The agent must re-construct the incident events and do a detailed analysis of the root causes.
If it is proved that the bug was a cause, then the analysis must extend to the surrounding context - 
the agents reasoning words that stand out (clues) and the patterns of reasoning/tool calling that surrounds the
incident. These must be recorded for use in later data analysis.

- *Error* — a tool call returns an error; the harness's error message is in the tool result — the face the
  model sees directly.
- *Confusion* — the model churns — reasons, retries, and resolves via shell (a fallback to shell tools).
  The bug blurs the harness's own surfaces (reads, rendered output, reloads), so this is the face the
  model sees and believes — the model's confusion is the signal.
- *Corruption* — the file's bytes changed without an error. Invisible to the model — only the byte audit
  sees it; proven only by the file's bytes captured before/after.

When done:
`incidents.update_report -> reasoning.write_snippet`
`incidents.save_investigation -> reasoning.write_snippet`

