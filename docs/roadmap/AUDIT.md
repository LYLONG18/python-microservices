# Project audit · 23 December 2026

**Verdict** — Continue the existing application. The checkout, inventory and dispatch foundations justify incremental work. A production launch still needs live integration, operational controls and an approved public baseline. This is a repository inventory, targeted source review and automated test run. It does not certify every line, asset license or deployed system.

## Evidence and gaps

| Area | Evidence in the imported tree | What remains |
|---|---|---|
| Workspace | 704 original files, pnpm 10.30.0, Turbo, shared map-basemap, types, TypeScript config and py-common. Existing docs/plans and docs/migrations | Reconcile older plans with this backlog and normalize reproducible workspace links |
| Storefront | 17 Next 16 page files in apps/web/app include catalog, product, wishlist, cart, checkout, invoice, profile, tracking, rider, policies and Google callback | Redesign and rebrand, test persistent wishlist across devices, order interruption, maps and mobile accessibility. WishlistContext uses browser storage |
| Admin | 10 routes in apps/admin/app cover login, overview, product list/create/edit, inventory, movements, orders, detail and dispatch | Dedicated customer, staff, campaign, moderation, finance, notification, report and settings screens are absent from the page inventory. Validate API support before building each |
| Gateway | backend/api-gateway/nginx.conf maps versioned routes and blocks /internal/. Compose exposes host ports for each service | Check direct-port isolation, authorization, CORS, timeout and retry behavior in a running stack |
| User | User and CustomerAddress models, account APIs, admin authentication tests and seed_users | Audit demo identities, Google credentials, session revocation, recovery, roles and cross-service scope checks |
| Product | Catalog, variants, images, movements, reservations and release_expired_reservations command | Prove locking on PostgreSQL and align cleanup between local and cluster deployments |
| Order | Cart, shipping, totals, status history, shipment and timeline models, admin stats, rider and internal APIs | Prove compensation under partial failures. Establish discount eligibility and immutable reporting |
| Payment | Payment and PaymentTransaction, verification routes and order matching logic | Demonstrate replay safety, late settlement handling and refund reconciliation with mocks. No live provider test or Bakong configuration |
| Notification | apps/notifications/views.py calls requests.post and SMTP in the delivery path | Persist events before sending, handle retries and dead letters, and collect delivery outcomes |
| Legacy Django | backend/ecommerce-django-backend has its own settings, apps and passing tests. Not among the nine Compose services | Hardcoded debug, key, hosts, exchange rate and tax override the intent of the example. Inventory dependencies before retiring or migrating |
| Infrastructure | Docker Compose, SQL initialization, gateway, five services and two profiled Next apps. Kustomize local renders 25 resources including nine Deployments, nine Services and a five-minute CronJob | Local overlay enables demo verification. No production overlay found. Replace sample secrets and isolate local database access. Verify probes, restore and rollback |
| Delivery | Four GitHub workflows for backend, frontend, image builds and security. Image PR trigger targets main | Cover development PRs consistently and require isolated integration checks before release |

No dedicated Celery or broker process appears in Compose. The map worker copied by frontend scripts is a browser component. The cluster CronJob already covers one periodic backend function. No separate service model for reviews, coupon redemption or refunds was identified in the primary model inventory. Treat these as proposed capabilities pending a contract review.

## Verification record

| Check | Result |
|---|---|
| Per-directory Python 3.14 pytest via uv dependencies | Notification 8, order 37, payment 21, product 20, user 19, legacy 15. All 120 passed |
| Vitest run from each Next app | Web 59 across 14 files, admin 13 across 5 files. All passed. The test environment warned that full document navigation is unsupported |
| node --test packages/map-basemap/src/index.test.mjs | 18 passed |
| Configuration | Nine private files ignored. All five Django settings imports loaded generated keys and port 5433. Database names, roles, passwords and shared keys matched Compose and SQL checks |
| Compose config and kubectl kustomize | Default profile seven services, all profile nine. Local overlay renders successfully |
| Live integration | Docker Desktop Linux engine pipe unavailable. No containers, live PostgreSQL locking, browser E2E, cluster deployment or external provider integration verified |
| Build and assurance | Production builds, full lint, typecheck, full secret scan, load testing and an independent security review remain open |

The 210 passing tests are separate from configuration checks. Django test mode uses isolated settings. Windows denied pnpm workspace links after package download. A direct Vitest run initially failed to collect three map-related files. Copying the same local map-basemap and types sources into ignored node_modules/@ec allowed a rerun of every suite. The copies do not update automatically. Restore normal pnpm links before editing shared packages. This workaround does not establish a clean install.

## Public release hold

The approved local history reset preserved the original file list and the existing infrastructure/docker/.env.example edit. The previous remote was left intact. The new public target was empty when checked. A Git push dry run failed because Windows denied credential-manager access and the GitHub CLI had no signed-in session. The connector can inspect the remote but cannot push the local Git history as a native Git transport.

Review seeded credentials and contact examples in seed_users.py and scripts/verify_* before publication. Check infrastructure/kubernetes/base/secrets/services-secrets.yaml, SQL roles, Django development keys, prior documents and artwork ownership. A targeted pattern search alone is insufficient clearance. Do not publish private configuration or rely on demo values in production. See [the workflow](WORKFLOW.md).
