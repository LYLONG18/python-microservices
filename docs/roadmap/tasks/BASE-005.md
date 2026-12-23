# BASE-005 · Service ownership

P0 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-003 · Reproducible tooling](BASE-003.md)

## Work

Start in `docs/roadmap, .github/workflows, infrastructure/docker`. Confirm exact files in the diff.

- [ ] Compare legacy URLs, fixtures and data against the five services. Inventory callers before deciding retirement.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A signed migration matrix preserves necessary history and identifies rollback owners.
- [ ] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-005-service-ownership`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
