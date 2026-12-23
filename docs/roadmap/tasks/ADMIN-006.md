# ADMIN-006 · Stock management

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-004 · Products and categories](ADMIN-004.md)
- [API-014 · Inventory safeguards](API-014.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Unify stock, restock and movement history with reservation breakdown.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A repeated adjustment records one movement and shows the operator and reason.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-006-stock-management`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
