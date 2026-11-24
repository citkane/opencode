# AGENTS — the pr-reporting scope

**Gate:** the bug is `BUG.md` — read it first. It is understood throughout all stages: all work in this scope
is in service of reproducing it.

## Load order

Each document is consistent in itself, given what the load order already established; the order carries the relationship
between them.

1. `BUG.md` — the bug, in the pre-PR state only.
2. `TERMS.md` — the scope's vocabulary.
3. `SCHEMA.md` — the data schema of the reproduction (top / middle / bottom).
4. `REASONING.md` — the current hypothesis and the state of the experiment; fluid.
5. `bug-reproduction/scaffolding/SCAFFOLD.md` — the method of the current stage (the scout loop).
6. `INCIDENTS.md` — the incident log.

## The fallacy of composition
"the fallacy" is a trigger term to come back to this section and ponder the fallacy of composition in context of
the scope.
It is a mechanism for the user to change the thinking mode of the model to suite the nature of the problem in the
given scope.

The general pattern to match is "[verb] the fallacy [scope]" eg. consider the fallacy in relation to [task]
A simple "consider the fallacy" will apply to the current contextual scope.
This is different to a statement form, eg "[subject] is a fallacy" or "fallacy: [subject]", which is NOT a trigger.

## Bad habits to be avoided

- Inventing concepts, categories, or problems that do not exist (slop)
- Duplication (DRY) — a fact has one home; a second copy is a drift engine
- Fossilising — absolute statements and labels outlive the state they describe
- Overengineering — structure that carries no load
- Verbosity — surplus words are a drift mechanism
- Presenting examples as canonical fact — the instance is read as the rule
- Stating facts in the negative — a prohibition makes the true state an exception to the rule
- Reasoning before reading the designated source
- Not fluidly reading context — meta tasks embedded in the target artifact
- Attributing my own derivations to the user — my output is not a user instruction; its borrowed authority
  blocks the change the user wants
- Churn — not yielding and asking when an inconsistency arises

## Incidents

The bug is present on the running harness, so incidents must be reported for later analysis.

Before a task that will edit a document, copy the target to /tmp, date-time stamped; the analysis then
has the pre-edit bytes.

Before each yield, evaluate: "Did I perform an edit since the user's last prompt?" "Did a tool error
occur while editing?" "Was I confused during editing?"

Two faces to look for:

- Error face: an obvious tool error, and/or a fallback to shell tools.
- Corruption face: confusion, and/or a fallback to shell tools. Caveat: the bug blurs the
  harness's own surfaces (reads, rendered output, reloads), so the corruption face is the one a
  victim cannot confirm from its own eyes — the confusion is the signal; bytes read during the
  incident are not evidence.

The task is only to write the incident report in `INCIDENTS.md`, using the template there.

## Record

`BUILD.md` (this directory).

## Branches

`dev` — the pre-PR source. `edit-contract` — the PR work (the fix), committed `29b11c0b98`, pushed to origin.
`git show <branch>:<path>` is the source linkage to them (e.g. the pre-PR edit tool:
`git show dev:packages/core/src/tool/plugin/edit.ts`). This branch (`pr-reporting`) is
the standalone record and reference point of the reproduction scope — it is not a merge candidate; its
history is reference history, noisy as needed. When a task needs the `dev` or `edit-contract` tree:
commit on this branch first, then `git checkout` the other; worktrees and `git show` are equally
valid when better suited to the task. Pushing is strictly a user-initiated action.
Commit at the boundary of a directed task, not per edit — the boundary is judged: a completed
housekeeping sequence, a change of subject in focus. The history is the record.

## Binaries

`binary/` holds the two hosts — `opencode_<version>_old` (the pre-PR build, built from `dev`) and
`opencode_<version>_new` (the post-PR build, built from `edit-contract`). A clean pull holds neither; the
genesis workflow builds them with bun (`mise.toml` at the branch root pins the toolchain). The elected
host is verified with the user at session start.
