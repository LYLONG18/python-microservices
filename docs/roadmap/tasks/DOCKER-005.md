# DOCKER-005 · Worker profile

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [DOCKER-003 · Startup and migration](DOCKER-003.md)
- [JOB-003 · Notification workers](JOB-003.md)
- [JOB-004 · Reservation schedule](JOB-004.md)

## Work

Start in `infrastructure/docker, infrastructure/postgres, scripts, service Dockerfiles`. Confirm exact files in the diff.

- [ ] Add the selected broker, queues, workers and scheduler with health checks and persistent storage.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] An isolated Compose checkout survives worker and broker restart without losing accepted work.
- [ ] Render both profiles, build uncached and smoke test from empty disposable volumes.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/DOCKER-005-worker-profile`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
