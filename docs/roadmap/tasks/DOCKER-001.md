# DOCKER-001 · Development isolation

P1 · Pending · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-006 · Local smoke baseline](BASE-006.md)

## Work

Start in `infrastructure/docker, infrastructure/postgres, scripts, service Dockerfiles`. Confirm exact files in the diff.

- [ ] Bind local published ports to loopback and parameterize service database passwords together with bootstrap SQL.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] Fresh databases accept generated role credentials and a restart preserves existing data.
- [ ] Render both profiles, build uncached and smoke test from empty disposable volumes.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/DOCKER-001-development-isolation`

| Evidence | Result |
|---|---|
| Tests and artifacts | Pending |
| Changed files and rollback | Pending |
| Commit and PR | Pending |
| CI and development merge | Pending |
