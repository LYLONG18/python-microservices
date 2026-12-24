# BASE-006 · Local smoke baseline

P0 · Completed · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-004 · Configuration drift](BASE-004.md)

## Work

Use the pinned backend Python environment, Git and Docker Compose with support for !reset and up --wait. Run from the repository root.

- [x] Start isolated Postgres and Compose, migrate, seed disposable users and inventory, then probe through Nginx.
- [x] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [x] All nine containers respond and a synthetic guest can add an available variant without a payment.
- [x] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [x] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Reproduction and rollback

1. Stage the intended source changes. The [runner](../../../scripts/smoke_compose.py) exports the Git index to a fresh ignored directory. Leave private environment files untracked.
2. Run `python scripts/check_guest_cart.py` to exercise the [guest probe](../../../scripts/probe_guest_cart.py) against Django with separate in-memory SQLite databases. The [offline check](../../../scripts/check_guest_cart.py) seeds Product and passes its catalog responses to the Order test client.
3. Run `python scripts/smoke_compose.py --check-only` to verify scoped names, private ports, service health checks and the Postgres volume without a daemon.
4. With a local Linux container engine running, run `python scripts/smoke_compose.py`. Compose builds the all profile and waits for Postgres, five Django services, Nginx and both login pages. Startup executes migrations. The runner checks for unapplied migrations and seeds users, catalog and shipping. It calls Nginx from Order with a random guest session, checks cart persistence and session isolation, then verifies empty payment tables. No checkout or provider call is part of this test.
5. The runner tears down its random project, local images and volumes on success or failure. After a hard interruption, identify the exact printed project using Docker labels and remove only that project's resources. Never run a blanket prune. Revert the scripts and roadmap updates to undo this task. No storefront, admin or service code changes.

The staged diff passed `git diff --cached --check`, `gitleaks git --pre-commit --staged --redact=100` and validation of 109 local Markdown links.

## Delivery record

Suggested branch `feat/BASE-006-local-smoke-baseline`

| Evidence | Result |
|---|---|
| Tests and artifacts | Django guest flow and nine-service configuration passed. The first export exceeded Windows path limits, fixed by using the repository cache. Clean export passed the guest check. Eight negative isolation checks rejected unsafe or incomplete configurations. The local Kustomize overlay rendered 25 resources. Both Docker engine pipes remain unavailable from the session after Desktop startup. Owner approved the [GitHub Actions smoke test](../../../.github/workflows/compose-smoke.yml) as the live gate. Require a successful run on the PR head before merging. |
| Changed files and rollback | Three scripts, PR workflow and roadmap records. See reproduction steps above. |
| Commit and PR | feat/BASE-006-local-smoke-baseline into development |
| CI and development merge | [Live smoke](https://github.com/LYLONG18/python-microservices/actions/runs/51489703651) passed with nine ready services, five migration checks, isolated carts and empty payment tables. [PR 7](https://github.com/LYLONG18/python-microservices/pull/7) merged as 3750d84. |
