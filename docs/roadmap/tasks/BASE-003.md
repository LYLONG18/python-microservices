# BASE-003 · Reproducible tooling

P0 · Completed · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-002 · Bootstrap development](BASE-002.md)

## Work

Start in `docs/roadmap, .github/workflows, infrastructure/docker`. Confirm exact files in the diff.

- [x] Pin Python, Node and pnpm in setup instructions and align all CI jobs with the lockfile.
- [x] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [x] A clean checkout can run both apps and six Python suites using documented commands.
- [x] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [x] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-003-reproducible-tooling`

| Evidence | Result |
|---|---|
| Tests and artifacts | Python 3.12.16 with the universal lock passed all 120 Django tests via scripts/run_all_tests.py. Node 22.24.0 passed 72 app tests and 18 map tests. pnpm 10.30.0 frozen lockfile validation passed. Windows denied workspace symlinks after package extraction, so local app tests used copies of the two workspace packages. Require a clean Linux install and build in CI. |
| Changed files and rollback | See [setup instructions](../ENVIRONMENT.md). Revert the workflow, version pins, dependency inputs and test runner together. Existing deployment images retain their minor version tags. |
| Commit and PR | [PR 4](https://github.com/LYLONG18/python-microservices/pull/4) · c9c92c9 |
| CI and development merge | Backend, frontend and security workflows passed. Merged into development as 5e02f94. |
