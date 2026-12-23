# DOCKER-002 · Image hygiene

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [DOCKER-001 · Development isolation](DOCKER-001.md)

## Work

Start in `infrastructure/docker, infrastructure/postgres, scripts, service Dockerfiles`. Confirm exact files in the diff.

- [ ] Use pinned build inputs, minimal runtime stages and unprivileged users. Inspect image history for secrets.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] All app images start without root and contain no private env files or development credentials.
- [ ] Render both profiles, build uncached and smoke test from empty disposable volumes.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/DOCKER-002-image-hygiene`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
