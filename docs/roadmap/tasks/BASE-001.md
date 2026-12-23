# BASE-001 · Public import review

P0 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

Begin from the local import. Review locally before any public push.

## Work

Start in `docs/roadmap, .github/workflows, infrastructure/docker`. Confirm exact files in the diff.

- [ ] Inspect seed_users, verification scripts, templates, Kustomize secrets and artwork rights. Replace personal samples with reserved domains in an approved sanitized baseline if needed.
- [ ] Document findings without copying sensitive values. Keep any required sanitization out of public ancestry.

## Acceptance and tests

- [ ] No personal credentials, unlicensed assets or live service secrets appear anywhere in the proposed Git history.
- [ ] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-001-public-import-review`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
