# DOCKER-003 · Startup and migration

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [DOCKER-002 · Image hygiene](DOCKER-002.md)

## Work

Start in `infrastructure/docker, infrastructure/postgres, scripts, service Dockerfiles`. Confirm exact files in the diff.

- [ ] Separate one-time migrations from replica startup. Gate dependents on real readiness.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Cold start, restart and failed migration are deterministic with no partial traffic.
- [ ] Render both profiles, build uncached and smoke test from empty disposable volumes.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/DOCKER-003-startup-and-migration`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
