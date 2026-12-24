# BASE-005 · Service ownership

P0 · Completed · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-003 · Reproducible tooling](BASE-003.md)

## Work

See the [migration matrix](../SERVICE_OWNERSHIP.md).

- [x] Compare legacy URLs, fixtures and data against the five services. Inventory callers before deciding retirement.
- [x] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [x] A signed migration matrix preserves necessary history and identifies rollback owners.
- [x] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [x] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Local verification

- Exported staged files with `git checkout-index --all --prefix=<fresh-directory>/` and ran the offline check there with the pinned backend dependencies. Legacy and five service settings loaded. A wrong cart upstream was rejected in a separate negative check.
- Checked relative Markdown links with Python pathlib (120 passed), reviewed the staged changes and ran `git diff --cached --check`, `git check-ignore` on local environment paths and `gitleaks git --pre-commit --staged --redact=100`. No whitespace issues, tracked private environment files or leaks found.
- `docker compose --profile all -f infrastructure/docker/docker-compose.yml config --services` rendered nine services. Docker Engine was unavailable for live requests. BASE-006 covers container startup.

## Delivery record

Suggested branch `feat/BASE-005-service-ownership`

| Evidence | Result |
|---|---|
| Tests and artifacts | Run `python scripts/check_service_ownership.py` with the backend test environment. All 20 legacy paths and 27 method pairs resolved, notification routes passed and 26 catalog entries matched. No live traffic or database snapshot was available. |
| Changed files and rollback | Revert the matrix, tracker, task notes, README and offline checker. No runtime changes. |
| Commit and PR | feat/BASE-005-service-ownership into development |
| CI and development merge | All three workflows passed. [PR 6](https://github.com/LYLONG18/python-microservices/pull/6) merged as 4ae19d7. Post-merge route check passed. |
