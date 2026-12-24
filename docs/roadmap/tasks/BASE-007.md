# BASE-007 · Branch checks

P0 · Testing · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-002 · Bootstrap development](BASE-002.md)

## Work

GitHub filters pull requests by target branch. Keep development and main as targets for every source branch, including feat/** and fix/**. Only build-images lacked development. The image workflow builds seven images without publishing them.

- [x] Cover feat and fix PRs to development in backend, frontend, image and security workflows.
- [x] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A deliberate failing fixture blocks a test PR and the corrected revision passes.
- [x] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [x] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Verification

Run `python -m pip install PyYAML==6.0.3` and `python scripts/test_branch_checks.py` in an isolated environment. Tests passed from a fresh Git index export. Removing development from the exported image trigger reproduced the failure. Staged checks included `git diff --cached --check`, Gitleaks and local link validation.

The merge procedure requires successful backend, frontend, security, image and Compose runs for the exact PR head. The repository reported no development branch protection during the test. A failed check stops this procedure. Server enforcement for other maintainers depends on GitHub settings.

## Delivery record

Suggested branch `feat/BASE-007-branch-checks`

| Evidence | Result |
|---|---|
| Tests and artifacts | Install PyYAML 6.0.3 and run `python scripts/test_branch_checks.py`. The original image trigger failed. A YAML quoting issue in the new job was caught locally and fixed. The [negative fixture](https://github.com/LYLONG18/python-microservices/actions/runs/51490684290/job/159125476201) failed as expected for build-images on c96cfd5. Merge was withheld. The corrected revision removes the fixture. Check the latest PR head before merge. |
| Changed files and rollback | Revert the backend coverage job, image trigger, regression test and roadmap updates. No application or deployment changes. |
| Commit and PR | [PR 8](https://github.com/LYLONG18/python-microservices/pull/8) into development |
| CI and development merge | Pending |
