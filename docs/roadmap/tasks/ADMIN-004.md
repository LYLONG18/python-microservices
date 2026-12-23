# ADMIN-004 · Products and categories

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [ADMIN-001 · Staff shell](ADMIN-001.md)
- [UI-005 · Tables and charts](UI-005.md)
- [API-002 · Catalog contract](API-002.md)

## Work

Start in `apps/admin/app, apps/admin/components, apps/admin/lib`. Confirm exact files in the diff.

- [ ] Add searchable product list, category editor, archive and bulk status changes.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Filtered pagination persists and linked categories cannot be removed silently.
- [ ] Run admin lint, typecheck, Vitest and build. Check staff, restricted and expired sessions on phone and desktop.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/ADMIN-004-products-and-categories`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
