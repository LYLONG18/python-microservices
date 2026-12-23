# BASE-003 · Reproducible tooling

P0 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-002 · Bootstrap development](BASE-002.md)

## Work

Start in `docs/roadmap, .github/workflows, infrastructure/docker`. Confirm exact files in the diff.

- [ ] Pin Python, Node and pnpm in setup instructions and align all CI jobs with the lockfile.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A clean checkout can run both apps and six Python suites using documented commands.
- [ ] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-003-reproducible-tooling`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
