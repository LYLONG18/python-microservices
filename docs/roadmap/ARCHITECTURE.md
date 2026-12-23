# Architecture and operating plan

## Current boundary

```text
Next web 3000   Next admin 3001
          \      /
        Nginx 80 /api/v1
        |     |       |      |         |
      user  product  order  payment  notification
       8001   8002    8003    8004     8005    host ports
        |     |       |      |         |
   PostgreSQL 16 with five databases and owner roles
```

Compose containers listen on 8000 per Django service. The gateway routes external requests and denies /internal/. Direct host ports bypass it, so require service authorization independently. The legacy backend is outside this graph. Keep it available for parity tests until all consumers are accounted for.

| Owner | Authoritative writes | Next proof |
|---|---|---|
| User | Accounts, addresses, identity | Revocation, recovery and operator scopes |
| Product | Categories, variants, images, movements and reservations | Concurrent final-unit reservation and expiry |
| Order | Carts, quote snapshots, order history, delivery | One outcome per checkout key with compensation |
| Payment | Payments and transactions | Amount matching, reconciliation and bounded refunds with test adapters |
| Notification | Delivery history | Durable retries, suppression and dead letter recovery |

## Proposed transaction flow

1. Order validates identity, quote version and cart. Reprice server side and capture the shipping and currency snapshot.
2. Reserve availability atomically in product. Persist the order and an outbox record together. If persistence fails, release the reservation or let a bounded expiry reconcile it.
3. Payment checks the order summary through authenticated internal calls. Match order, amount, currency and transaction reference before any transition. Retry processing with the same idempotency key.
4. Confirm stock once on settlement. If payment arrives after expiry, isolate the order for reconciliation before promising fulfillment. Record cancellation or refund separately from shipment status.
5. Dispatch delivery events to notification workers. Render customer and staff status from server history. Carry a correlation ID through all calls and omit sensitive payloads from logs.

Use service-owned migrations, versioned OpenAPI and typed clients. Prefer additive changes, then migrate consumers, then remove old fields. Avoid cross-database joins. Generate reports from authoritative snapshots or replayable events. Exercise rollback against a restored disposable PostgreSQL dataset.

## Workers and containers

Start with notification delivery, where blocking network calls are visible today. Measure load before selecting Celery plus RabbitMQ versus a Postgres-backed queue. Use Redis only for a defined cache need with TTL and invalidation. Outbox fields include event ID, aggregate ID, version, attempts and next run time. Use bounded exponential backoff with jitter, unique delivery IDs, poison-message quarantine and authorized replay. Isolate reports and reconciliation from short notification jobs. Keep the existing Kubernetes reservation CronJob unless a replacement is proven and the prior scheduler is disabled.

Build unprivileged immutable images in CI with development reload disabled. Test fresh and warm volumes, scoped DB credentials, health checks, migration failure and local mail capture. Isolate services on private networks. Run workers as separate processes with graceful shutdown. Establish a storage policy for uploaded media before increasing replicas.

## Staging and production

Extend Kustomize base with distinct staging and production overlays. Use TLS ingress, restricted staff access, service accounts, NetworkPolicies, external secrets, startup/readiness probes, disruption budgets and resource limits. Run schema migrations once before rollout. Prefer managed Postgres where available after comparing restore cost. Rehearse point-in-time recovery and media restore. Scale HTTP pods on sustained demand and workers on queue age. Never share credentials between environments.

Collect structured logs, tracing and metrics for latency, 5xx, database saturation, failed checkouts, reservation drift, queue age and compensation failures. Define budgets after measuring staging traffic. Alert an assigned owner with a runbook and test recovery. Promote a scanned image digest only after staging passes. Roll back to the prior digest if health or order consistency fails. Pause affected writes if rollback is schema-incompatible. Owner controls the main release.
