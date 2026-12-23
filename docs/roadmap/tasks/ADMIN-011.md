# ADMIN-011 · Payments and refunds

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-008 · Order detail](ADMIN-008.md)
- [API-015 · Refund ledger](API-015.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Separate payment review, refund request, approval and reconciliation views.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A request cannot be approved twice and unavailable providers never report success.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-011-payments-and-refunds`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
