# Delivery plan

**First action** — [BASE-001 · public import review](tasks/BASE-001.md). The existing source is a local snapshot on development. Publishing to a public repository needs a clean import and functioning Git authentication. [PLAN-001](WORKFLOW.md) covers this planning package separately from the backlog.

## Milestones and exit conditions

| Milestone | Work | Exit |
|---|---|---|
| 1 · Reproduce | BASE-001 through 007 | Safe remote, reproducible tests, isolated database, gateway and both apps smoke tested |
| 2 · Decide | BRAND, UI, API-016 and API-017 | Owner approves name and direction. Both clients share a theme and versioned contract |
| 3 · Sell | API-001 through 009, API-014, WEB-001 through 013 | Guest and account orders survive stock contention and delayed payment results in a test environment |
| 4 · Operate | ADMIN, remaining API and WEB work | Staff can fulfill and reconcile an order. Public content and moderation respect permissions |
| 5 · Recover | JOB and DOCKER alongside milestones 3 and 4 | A worker crash, broker restart and repeated delivery preserve order integrity |
| 6 · Stage | K8S and OPS | Staging passes the release rehearsal. Owner decides when to merge main |

Milestones describe outcomes. Use [the dependency table](PROGRESS.md) for execution order. For instance API-014 must precede API-006, and ADMIN-016 waits for JOB-003. Development can proceed in independent streams once prerequisites pass.

## Scope and decisions

98 tasks cover 7 foundation, 4 branding, 7 shared UI, 17 storefront, 18 admin, 17 service, 7 worker, 5 Docker, 6 Kubernetes and 10 quality or release deliverables. P0 addresses foundations or material risk. P1 is core delivery. P2 expands the product and can be deferred by revising the release scope. Count tasks equally for completion reporting only. Effort varies.

Assume a single retailer with staff and riders. Multi-vendor payouts, seller onboarding and native apps need separate product decisions. Preserve current URLs where possible. Approve identity before rollout, confirm tax, currency and refund policies before checkout sign-off, and choose hosting, data residency, expected traffic and recovery targets before infrastructure procurement. Bakong credentials and live verification are excluded. No live payment launch until the owner supplies an approved provider configuration and live readiness evidence separately.

## Navigation

[Audit](AUDIT.md) · [Environment](ENVIRONMENT.md) · [Design](DESIGN.md) · [Architecture](ARCHITECTURE.md) · [Workflow](WORKFLOW.md) · [Tracker](PROGRESS.md)
