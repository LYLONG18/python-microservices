# Service ownership and migration decision

**Decision** — Retain legacy Django for tests, historical reads and rollback planning. Keep the gateway pointed at the split services. No deployment, data transfer, retirement or provider change is authorized here.

**Owner sign-off** — LYLONG18 approved the five-service ownership matrix in the BASE-005 project conversation. Live migration and retirement require separate approval.

## Migration matrix

Each service lead owns reconciliation and rollback for its rows. Assign a named operator to each role before a rehearsal. Ports below are local host ports. The service databases remain independent.

| Owner and rollback lead | Legacy records | Preserve and reconcile before switching writes |
|---|---|---|
| User · 8001 · user_db | User, CustomerAddress | Preserve IDs or a durable ID map, password hashes, staff flags, ownership and address defaults. Validate unique identities and invalidate old sessions at cutover. |
| Product · 8002 · product_db | Category, Product, ProductVariant, ProductImage | Preserve parent links, slugs, SKUs, variant attributes, prices and image order and URLs. Check unique keys and image availability. |
| Product | StockMovement and variant balances | Retain signed quantities, balances, references and timestamps. Reconcile the ledger with physical stock. Import a balance once and avoid reapplying movements. Resolve outstanding reservations with Order before enabling expiry workers. |
| Order · 8003 · order_db | Cart, CartItem | Preserve guest session keys, user mapping, variant IDs, quantities and selection. Populate line snapshots from verified variants and recheck price and availability at checkout. |
| Order | ShippingMethod, Order, OrderItem, OrderStatusHistory | Preserve UUIDs, order numbers, shipping and address snapshots, line prices, tax, FX, USD/KHR totals, tracking, actors and event order. Map scalar user and variant IDs. Issue guest access securely. Create shipment, timeline and reservation links only from verified evidence. |
| Payment · 8004 · payment_db | Payment, PaymentTransaction | Map order foreign keys to order IDs and numbers. Retain amounts, currencies, statuses, KHQR metadata, references, paid times and restricted audit payloads. Reconcile provider references and pending or expired payments before resuming verification. Never replay charges. |
| Notification · 8005 · notification_db | No legacy equivalent | Preserve any existing target messages, idempotency keys and read state. Pause outbound workers on rollback. Do not emit historic events during import. |

## API comparison

Paths below follow `/api/v1/` and include the final slash. The [offline check](../../scripts/check_service_ownership.py) resolves representative IDs against legacy and service Django URL configurations and compares declared methods and Nginx targets. It does not exercise payloads, permissions, database writes or running containers.

| Gateway destination | Legacy paths and methods |
|---|---|
| User | POST auth/{register,login,google,refresh}/ · GET/PUT/PATCH users/me/ · GET users/{id}/ · GET/POST addresses/ · GET/PUT/PATCH/DELETE addresses/{id}/ |
| Product | GET catalog/categories/ · GET catalog/products/ · GET catalog/products/{slug}/ |
| Order | GET cart/ · POST cart/items/ · PATCH/DELETE cart/items/{id}/ · GET orders/shipping-methods/ · POST orders/checkout/ · GET orders/{order_number}/ |
| Payment | GET payments/{uuid}/status/ · POST payments/{uuid}/verify/ · POST payments/khqr/generate/ |
| Notification | New GET notifications/ and service-only POST /internal/notifications/ |

Payment UUID parameter names differ internally. Exercise guest order access with `X-Order-Token` before switching clients. Staff operations, inventory reservations, dispatch, tracking, payment refresh and notification reads need separate coverage. Do not assume legacy support for those features or gateway support for Django admin, API discovery, format suffixes or internal URLs. Gateway health is static. Probe each service's own `/health/` too.

## Caller inventory

| Source | Observed behavior and follow-up |
|---|---|
| [Storefront](../../apps/web/lib/apiClient.ts), lib/api.ts and context/AuthContext.tsx | Server prefers INTERNAL_API_URL then NEXT_PUBLIC_API_URL. Browser uses the public URL with a Kubernetes host/port override to 30080. Missing configuration can send requests to 127.0.0.1:8000, potentially standalone Django. Verify both browser and SSR traffic. |
| [Admin](../../apps/admin/lib/adminApiClient.ts) | Defaults to 127.0.0.1/api/v1 on port 80. Exercise staff-only actions separately. |
| Docker and [gateway](../../backend/api-gateway/nginx.conf) | Browser uses host port 80 and server uses http://gateway/api/v1. Container port 8000 belongs to each service. No legacy upstream found. |
| scripts/verify_{admin,delivery,e2e}_pipeline.py, scripts/verify_security_hardening.py, scripts/seed_products.py and test_live_gateway.py | Gateway callers. Security checks also reach Order directly on 8003. Keep seeds out of live environments. |
| .github/workflows/backend-tests.yml, scripts/run_all_tests.py, backend/requirements-test.in and ruff.toml | Retain legacy test, dependency and tooling references until archived coverage has a replacement. |

## Data evidence and rollback gates

The two `apps/catalog/management/commands/seed_data.json` files match byte for byte with 26 entries. Legacy seed_catalog and Order seed_shipping define the same shipping codes and USD fees, phnom_penh_express 2.50, phnom_penh_standard 0 and provincial 3.00. Seeds cannot establish actual balances or transaction counts. The legacy SQLite file was absent locally and no live snapshot or access logs were available.

1. Before retirement, identify callers from gateway and standalone logs, scheduled jobs, deployed environment values and external integrations across a full business cycle. Resolve direct callers and obtain owner acceptance of observed traffic.
2. Keep legacy source and migrations with encrypted, access-controlled backups of every participating database and media store. Record restore points, checksums, schema versions and ID mappings outside Git. Verify a restore in isolation.
3. Freeze writes and workers, drain queues and reconcile counts by status, orphan references, inventory, monetary totals by currency and event chronology. A discrepancy blocks cutover. Require service leads and release owner to approve a rehearsal and recovery window.
4. Before new writes, the release owner can restore the previous tested routing and applications. After writes, freeze again, capture deltas and have each lead reconcile its rows against the restore point. Payment verifies provider state first. Keep unsupported features disabled and never redirect to legacy blindly. Resume traffic and workers only after reconciliation and smoke tests pass.

For BASE-005 itself, revert the documentation and checker commit to roll back. Runtime behavior is unchanged.
