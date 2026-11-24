# AGENTS — the pr-reporting scope

**Gate:** the bug is `BUG.md` — read it first. The bug, in its pre-PR state (BD-1 through BD-10 and their
interrelationship), is understood throughout all stages: all work in this scope is in service of reproducing it.

## Load order

Each document is consistent in itself, given what the load order already established; the order carries the relationship
between them.

1. `BUG.md` — the bug, in the pre-PR state only.
2. `TERMS.md` — the scope's vocabulary, defined once.
3. `SCHEMA.md` — the data schema of the reproduction (top / middle / bottom).
4. `REASONING.md` — the current hypothesis and the state of the experiment; fluid. It carries the pointer to `bug-
   reproduction/DATA.md` (the fact-base interface), which is off-chain.
5. `bug-reproduction/scaffolding/SCAFFOLD.md` — the method of the current stage (the scout loop).
6. `INCIDENTS.md` — the incident log: evidence presented, not yet verified — not canonical fact.

## Bad habits to be avoided

- Inventing concepts, categories, or problems that do not exist (slop)
- Introducing duplication in prose (DRY) — a fact has one home
- Fossilising statements that may not always be true — labels included: a stamp such as "canonical" asserts a permanence
  the text outgrows
- Overengineering — structure and words that carry no load
- Adding unneeded verbosity — surplus words are a drift mechanism
- Presenting examples as canonical fact
- Stating facts in the negative — a prohibition makes the true state read as an exception to the rule
- Reasoning before reading the designated source
- Churn — not yielding and asking when an inconsistency arises
- Pushing without explicit instruction — commit is free, push is explicit

## Incidents

The bug is present on the running harness, so incidents must be reported for later analysis.

Before each yield, evaluate: "Did I perform an edit since the user's last prompt?" "Did a tool error
occur while editing?" "Was I confused during editing?"

Two faces to look for:

- Error face: an obvious tool error, and/or a fallback to shell tools.
- Corruption face: confusion, and/or a fallback to shell tools. Caveat: the bug blurs the
  harness's own surfaces (reads, rendered output, reloads), so the corruption face is the one a
  victim cannot confirm from its own eyes — the confusion is the signal; bytes read during the
  incident are not evidence.

The task is only to write the incident report in `INCIDENTS.md`:

    ## <date> — <short title>

    **What happened:** <a brief record of what happened>

    **Suspicion:** <error face / corruption face>

    **Reconstruction:** date/time, session id, branch + git hashes, trace DB location, host binary

**The record:** `BUILD.md` (this directory) — the record of the NOW state; the sanity check on what happened.

**The branches (this repo):** `dev` — the pre-PR source. `edit-contract` — the PR work (the fix), committed `29b11c0b98`
and pushed to origin. `git show <branch>:<path>` is the source linkage to them (e.g. the pre-PR edit tool: `git show
dev:packages/core/src/tool/plugin/edit.ts`). This branch (`pr-reporting`) is the standalone record and reference point
of the reproduction scope — it is not a merge candidate; its history is reference history, noisy as needed. When a task
needs the `dev` or `edit-contract` tree: commit on this branch first, then `git checkout` the other; worktrees and `git
show` are equally valid when better suited to the task.

**The binaries:** `binary/` holds the two hosts — `opencode_<version>_old` (the pre-PR build, built from `dev`) and
`opencode_<version>_new` (the post-PR build, built from `edit-contract`). A clean pull holds neither; the genesis
workflow builds them with bun (`mise.toml` at the branch root pins the toolchain). The elected host is verified with the
user at session start.
