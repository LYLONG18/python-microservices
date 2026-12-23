# ADMIN-009 · Dispatch

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-008 · Order detail](ADMIN-008.md)
- [API-009 · Delivery privacy](API-009.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Improve rider assignment, map, delivery exceptions and timeline controls.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A reassigned shipment invalidates old rider access and updates tracking.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-009-dispatch`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
