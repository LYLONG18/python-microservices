# Git, verification and handoff

**PLAN-001** covers environment setup, audit and roadmap. Local baseline db825d7 contains the supplied source snapshot. The planning branch is feat/PLAN-001-project-roadmap. No environment values belong in Git. The destination is [LYLONG18/python-microservices](https://github.com/LYLONG18/python-microservices), public and empty at discovery.

## Bootstrap

Review the local root before publication. If any sensitive examples require replacement, prepare a clean initial tree with no sensitive parent before uploading. Merely deleting a file in a later commit leaves the old version public. Keep corrections on dedicated local branches and preserve the working source. Use owner authentication without sharing a token in chat. Confirm the remote is still empty before first push. Create development as the first remote branch, then push the tested planning branch and open a PR into development. Document local bootstrap work and verify the resulting remote tree. Stop for unexpected remote commits. Never force push or create, push to or merge main. The owner handles main.

## Each task

1. Read the task and prerequisites. Fetch origin, fast-forward development and preserve unrelated local edits. Create feat/ID-description or fix/ID-description before editing.
2. Add a failing regression case where practical, implement the smallest coherent change, then run the checks below. Capture actual commands, results, known limitations and rollback in the task record.
3. Review the staged diff, run git diff --cached --check and scan for secrets. Verify private .env files are ignored. Update the tracker and task. Commit with the ID. A failing or unavailable required check blocks pushing. Do not mark unrun checks as passing.
4. Push only that task branch after local checks pass. Open a PR targeting development with evidence and risk notes. Wait for required CI and reviews. Fix failures on the task branch and retest before every push.
5. Merge only into development when green and permitted. Verify the remote merge and smoke test. Record the merge reference in the PR and reconcile tracker metadata in the next change. Report failures as blocked. Main stays with the owner.

## Required local evidence by scope

| Change | Minimum evidence |
|---|---|
| Docs and environment | Link and dependency validation, Git ignore checks, Compose render and settings import. Use redacted output |
| Django | Per-service python -m pytest, manage.py check, makemigrations --check --dry-run and PostgreSQL migration or locking tests where affected |
| Web or admin | pnpm --filter web or admin with lint, typecheck, test and build. Check both for shared changes. Include responsive and keyboard evidence |
| Gateway or API | Contract tests, direct permission checks, browser CORS, guest and staff journeys |
| Workers | Disposable broker, retry and crash simulation, deduplication and safe replay |
| Docker and Kubernetes | Profile validation, clean builds and smoke tests, Kustomize render, isolated server dry-run and rollback where applicable |
| Security and release | Secret scan, dependency and image review, authorization negatives, staging restore and rollback evidence |

Status flow is Pending → In progress → Testing → Ready for merge → Completed. Use Blocked with the failing command and recovery action. Never send real email, payment or customer messages as a test.
