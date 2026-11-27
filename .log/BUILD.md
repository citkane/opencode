# BUILD — the build record (the pr-reporting scope)

Current state (2026-11-27):

- The workspace is organized by domain: `bugdef/` (BUG, TAXONOMY),
  `data/` (DATA, data.sqlite), `scaffold/` (SCAFFOLD + EXTRACTION /
  TRANSFORM / LOAD), `production/` (PRODUCTION), `agent/`, `src/` (the
  scout code), `.log/` (this file, INCIDENTS); AGENTS + TERMS at the root.
- Load order: BUG → TERMS → SCAFFOLD → PRODUCTION; SCAFFOLD loads its
  stage files with it. All document references are flattened to bare
  ALLCAPS file names — no relative paths.
- REASONING is renamed PRODUCTION (production/); its mode table is
  re-keyed onto the catalogue codes (the conformance debt below is
  retired). SCHEMA is dissolved — the ETL pipeline stands in SCAFFOLD +
  the stage files, the deliverable in PRODUCTION.
- The data is at genesis: data.sqlite is schema-only; the population is
  rebuilt by the loop, and the reproduction is read out of the load.

**Meta context (bearing, not for loading):** the top-level coordination
lives in the user directory
`~/.opencode/plan/opencode/edit-contract/` — `PLAN.md` (the
coordinator) and `BUILD.md` (this document's predecessor: the PR-work
record). In case it is needed.

**Guardrail:** references to the user directory space belong in this file only.
