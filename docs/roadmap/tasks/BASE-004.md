# BASE-004 · Configuration drift

P0 · Completed · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-003 · Reproducible tooling](BASE-003.md)

## Work

Start in `docs/roadmap, .github/workflows, infrastructure/docker`. Confirm exact files in the diff.

- [x] Document omitted OAuth, mail and map variables in safe examples and validate required keys in CI.
- [x] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [x] Blank provider credentials disable optional features and production rejects defaults.
- [x] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [x] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-004-configuration-drift`

| Evidence | Result |
|---|---|
| Tests and artifacts | 122 Django tests, 62 web tests and two configuration tests passed. Compose rendered nine services and the local overlay rendered 25 resources. Five service checks passed without migration drift. Storefront production build passed using catalog fallback because the local gateway was offline. External integrations remain unverified. |
| Changed files and rollback | [Provider and deployment settings](../ENVIRONMENT.md) cover examples, build arguments, runtime checks and rollback. Legacy Django stays outside this contract. |
| Commit and PR | feat/BASE-004-configuration-drift into development |
| CI and development merge | [PR 5](https://github.com/LYLONG18/python-microservices/pull/5) merged as cfea368 |
