# ADMIN-003 · Overview

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-001 · Staff shell](ADMIN-001.md)
- [UI-005 · Tables and charts](UI-005.md)
- [API-013 · Reporting contract](API-013.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Redesign order stats, revenue trend, low stock and dispatch queue with drilldowns.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Date range and currency match underlying orders and empty ranges show no invented totals.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-003-overview`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
