# INCIDENTS — the incident log

**Gate:** this is an incident log to assist with analysis. Its entries
are evidence presented, not yet verified — they are not canonical fact.

Entry form: dated, titled — what happened (a brief record), the
suspicion, and the reconstruction (date/time, session id, git
hashes, the DB location). An entry is a reconstruction kit; the
analysis is a separate, later step.

## 2026-11-24 — reflow round: corruption-face suspicion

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
