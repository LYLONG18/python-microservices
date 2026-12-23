# BASE-001 · Public import review

P0 · Completed · Current files only

[Tracker](../PROGRESS.md) · [Workflow](../WORKFLOW.md)

## Decision and scope

The first import was already public at review time. The owner identified contact information as the concern, confirmed ownership of the artwork and subsequently approved a regular pull request targeting development only. Keep the repository public and retain customer-facing store support contacts. Preserve existing history and main. Keep the separate parentless snapshot local.

## Review record

- [x] Reviewed user seeds, account demos, order samples, dispatch contacts, verification scripts, example files, SQL initialization, Kustomize secrets and earlier planning examples. Replaced demo identities with reserved example.com addresses, synthetic delivery details and neutral labels. Kept storefront support channels and payment provider configuration unchanged.
- [x] Checked 96 tracked artwork paths representing 49 unique Git blobs across both apps. Owner confirmed creation or ownership. No separate asset license file was found. The project README license link does not provide a portable license file. Do not infer blanket redistribution terms for third parties.
- [x] The owner reported no live credential reuse. Development role passwords, demo logins and local manifest defaults remain public development fixtures. Never reuse them for deployed services. No local environment file belongs in the snapshot.
- [x] Prepared a parentless local snapshot with GitHub no-reply author and committer metadata. Old branches remain separate. Local Git email configuration applies only to this repository.
- [x] Historical removal is outside the approved scope. A normal PR would retain the original commits. A future replacement needs owner authorization, verified target refs and coordination with collaborators. Existing PR views, forks, downloads and caches may retain copies. See [GitHub guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

## Reproduction and evidence

1. Inspect git status, git diff --cached --check and git ls-files. Export a fresh tracked tree via git checkout-index --all --prefix to an empty directory. Confirm private environment files are absent.
2. Run Gitleaks 8.24.3 with full redaction against the Git history and from inside the clean export. The initial history and export had one generic-api-key match in the payment service example at lines 24–25. The token assignment is empty and the next line sets a timeout. Treat this as a reviewed false positive only while both lines remain unchanged. No rule or scanner was disabled.
3. Compare against 34 contact strings derived locally from the original author, seed, demo profile, order, dispatch and verification sources. No matches remained in checked text files. Check the candidate's own ancestry separately from pre-existing refs.
4. Run python -m pytest in the five services, legacy backend and packages/py-common. Run Vitest in both apps and node --test packages/map-basemap/src/index.test.mjs. Check user and order services with manage.py check and makemigrations --check --dry-run. Use disposable development data only.

## Operational limits

Changing fixtures does not migrate existing databases, browser storage or old clones. Use a fresh disposable database for demo seeding. Simulated delivery numbers are test values and must not be dialed. No live service, customer data or payment integration was exercised. Frontend tests used the locally copied workspace dependencies described in the audit. The owner's original local development and planning refs are retained for recovery. Do not publish those refs as a substitute for this candidate.

| Record | State |
|---|---|
| Local snapshot | local/BASE-001-clean-snapshot (8ba0062), separate from the PR branch |
| Verification | 214 passed (120 Django, 4 Python shared, 72 frontend, 18 map). User and order system checks passed without migration drift. No hosted CI for this candidate |
| PR and remote integration | [PR 2](https://github.com/LYLONG18/python-microservices/pull/2) merged 576d566 into development as fe72e93 after frontend, backend and security checks passed. Revert the PR only after reviewing the contact information it would restore. |
