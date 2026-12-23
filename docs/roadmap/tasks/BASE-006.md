# BASE-006 · Local smoke baseline

P0 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-004 · Configuration drift](BASE-004.md)

## Work

Start in `docs/roadmap, .github/workflows, infrastructure/docker`. Confirm exact files in the diff.

- [ ] Start isolated Postgres and Compose, migrate, seed disposable users and inventory, then probe through Nginx.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] All nine containers respond and a synthetic guest can add an available variant without a payment.
- [ ] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-006-local-smoke-baseline`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
