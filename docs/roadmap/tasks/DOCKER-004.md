# DOCKER-004 · Frontend networking

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [DOCKER-002 · Image hygiene](DOCKER-002.md)

## Work

Start in `infrastructure/docker, infrastructure/postgres, scripts, service Dockerfiles`. Confirm exact files in the diff.

- [ ] Verify browser versus server API origins, build-time variables, Google callback and map worker packaging.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Both production builds reach the gateway and no container hostname reaches browser requests.
- [ ] Render both profiles, build uncached and smoke test from empty disposable volumes.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/DOCKER-004-frontend-networking`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
