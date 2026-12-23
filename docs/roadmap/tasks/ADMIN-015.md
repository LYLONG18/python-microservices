# ADMIN-015 · Staff and audit

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-001 · Staff shell](ADMIN-001.md)
- [API-003 · Operator authorization](API-003.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Add role assignment, permission matrix and searchable security event log.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Self elevation and removal of the last administrator are blocked.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-015-staff-and-audit`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
