# ADMIN-017 · Store settings

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-015 · Staff and audit](ADMIN-015.md)
- [API-012 · Store content](API-012.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Implement public store preferences with revision history and rollback.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Secrets are never returned to the browser and changes invalidate public caches.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-017-store-settings`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
