# BASE-007 · Branch checks

P0 · Testing · [Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Prerequisites

- [BASE-002 · Bootstrap development](BASE-002.md)

## Work

GitHub filters pull requests by target branch. Keep development and main as targets for every source branch, including feat/** and fix/**. Only build-images lacked development. The image workflow builds seven images without publishing them.

- [ ] Cover feat and fix PRs to development in backend, frontend, image and security workflows.
- [ ] Check the affected callers and document behavior changes or rollback steps.

## Acceptance and tests

- [ ] A deliberate failing fixture blocks a test PR and the corrected revision passes.
- [ ] Review the staged diff, scan secrets and reproduce from a clean checkout.
- [ ] Record commands, outcomes and failures before pushing. Follow the bootstrap exception for BASE-001 and BASE-002.

## Delivery record

Suggested branch `feat/BASE-007-branch-checks`

| Evidence | Result |
|---|---|
| Tests and artifacts | Install PyYAML 6.0.3 and run `python scripts/test_branch_checks.py`. The original image trigger failed. A YAML quoting issue in the new job was caught locally and fixed. Test the negative fixture on the PR runner only, then remove it and verify every required workflow. |
| Changed files and rollback | Revert the backend coverage job, image trigger, regression test and roadmap updates. No application or deployment changes. |
| Commit and PR | Pending |
| CI and development merge | Pending |
