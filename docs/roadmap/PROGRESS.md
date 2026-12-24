# Implementation tracker

PLAN-001 covers the audit and planning handoff. It is separate from these 98 tasks. Use the statuses below to select the next unfinished task. Within each group follow prerequisites, not number order. Update this table and the linked task in the same PR. Only mark complete after verified integration into development.

| ID | Deliverable | Priority | Requires | Status |
|---|---|---|---|---|
| [BASE-001](tasks/BASE-001.md) | Public import review | P0 | None | Completed · [PR 2](https://github.com/LYLONG18/python-microservices/pull/2) |
| [BASE-002](tasks/BASE-002.md) | Bootstrap development | P0 | BASE-001 | Completed · [PR 1](https://github.com/LYLONG18/python-microservices/pull/1) |
| [BASE-003](tasks/BASE-003.md) | Reproducible tooling | P0 | BASE-002 | Completed · [PR 4](https://github.com/LYLONG18/python-microservices/pull/4) |
| [BASE-004](tasks/BASE-004.md) | Configuration drift | P0 | BASE-003 | Completed · [PR 5](https://github.com/LYLONG18/python-microservices/pull/5) |
| [BASE-005](tasks/BASE-005.md) | Service ownership | P0 | BASE-003 | Completed · [PR 6](https://github.com/LYLONG18/python-microservices/pull/6) |
| [BASE-006](tasks/BASE-006.md) | Local smoke baseline | P0 | BASE-004 | Completed · [PR 7](https://github.com/LYLONG18/python-microservices/pull/7) |
| [BASE-007](tasks/BASE-007.md) | Branch checks | P0 | BASE-002 | Testing |
| [BRAND-001](tasks/BRAND-001.md) | Name and positioning | P1 | BASE-002 | Pending |
| [BRAND-002](tasks/BRAND-002.md) | Logo family | P1 | BRAND-001 | Pending |
| [BRAND-003](tasks/BRAND-003.md) | Color and typography | P1 | BRAND-001 | Pending |
| [BRAND-004](tasks/BRAND-004.md) | Brand inventory | P1 | BRAND-001 | Pending |
| [UI-001](tasks/UI-001.md) | Shared tokens | P1 | BRAND-003 | Pending |
| [UI-002](tasks/UI-002.md) | Accessible primitives | P1 | UI-001 | Pending |
| [UI-003](tasks/UI-003.md) | Overlays and feedback | P1 | UI-002 | Pending |
| [UI-004](tasks/UI-004.md) | Theme persistence | P2 | UI-001 | Pending |
| [UI-005](tasks/UI-005.md) | Tables and charts | P1 | UI-002 | Pending |
| [UI-006](tasks/UI-006.md) | Shared commerce formats | P1 | UI-001 | Pending |
| [UI-007](tasks/UI-007.md) | Identity rollout | P1 | BRAND-002, BRAND-004, UI-001 | Pending |
| [WEB-001](tasks/WEB-001.md) | Navigation and footer | P1 | UI-003, UI-007 | Pending |
| [WEB-002](tasks/WEB-002.md) | Homepage | P1 | WEB-001 | Pending |
| [WEB-003](tasks/WEB-003.md) | Catalog browsing | P1 | WEB-001, API-002 | Pending |
| [WEB-004](tasks/WEB-004.md) | Search suggestions | P1 | WEB-003 | Pending |
| [WEB-005](tasks/WEB-005.md) | Product details | P1 | WEB-003, UI-006 | Pending |
| [WEB-006](tasks/WEB-006.md) | Wishlist | P2 | WEB-005, API-004 | Pending |
| [WEB-007](tasks/WEB-007.md) | Cart | P1 | WEB-005, API-005 | Pending |
| [WEB-008](tasks/WEB-008.md) | Sign in and recovery | P1 | WEB-001, API-001 | Pending |
| [WEB-009](tasks/WEB-009.md) | Account and addresses | P1 | WEB-008 | Pending |
| [WEB-010](tasks/WEB-010.md) | Checkout | P1 | WEB-007, API-006 | Pending |
| [WEB-011](tasks/WEB-011.md) | Payment states | P1 | WEB-010, API-007 | Pending |
| [WEB-012](tasks/WEB-012.md) | Order history and invoices | P1 | WEB-011, API-008 | Pending |
| [WEB-013](tasks/WEB-013.md) | Tracking and rider | P1 | WEB-012, API-009 | Pending |
| [WEB-014](tasks/WEB-014.md) | Reviews | P2 | WEB-005, API-011 | Pending |
| [WEB-015](tasks/WEB-015.md) | Promotions and newsletter | P2 | WEB-010, API-010, API-012 | Pending |
| [WEB-016](tasks/WEB-016.md) | Content pages | P1 | WEB-001 | Pending |
| [WEB-017](tasks/WEB-017.md) | SEO and speed | P1 | WEB-005, WEB-016 | Pending |
| [ADMIN-001](tasks/ADMIN-001.md) | Staff shell | P1 | UI-003, UI-007, API-003 | Pending |
| [ADMIN-002](tasks/ADMIN-002.md) | Staff login | P1 | ADMIN-001 | Pending |
| [ADMIN-003](tasks/ADMIN-003.md) | Overview | P1 | ADMIN-001, UI-005, API-013 | Pending |
| [ADMIN-004](tasks/ADMIN-004.md) | Products and categories | P1 | ADMIN-001, UI-005, API-002 | Pending |
| [ADMIN-005](tasks/ADMIN-005.md) | Variant editor | P1 | ADMIN-004 | Pending |
| [ADMIN-006](tasks/ADMIN-006.md) | Stock management | P1 | ADMIN-004, API-014 | Pending |
| [ADMIN-007](tasks/ADMIN-007.md) | Order queue | P1 | ADMIN-001, API-013 | Pending |
| [ADMIN-008](tasks/ADMIN-008.md) | Order detail | P1 | ADMIN-007, API-008 | Pending |
| [ADMIN-009](tasks/ADMIN-009.md) | Dispatch | P1 | ADMIN-008, API-009 | Pending |
| [ADMIN-010](tasks/ADMIN-010.md) | Customers | P1 | ADMIN-001, API-003 | Pending |
| [ADMIN-011](tasks/ADMIN-011.md) | Payments and refunds | P1 | ADMIN-008, API-015 | Pending |
| [ADMIN-012](tasks/ADMIN-012.md) | Promotions | P2 | ADMIN-001, API-010 | Pending |
| [ADMIN-013](tasks/ADMIN-013.md) | Homepage editor | P1 | ADMIN-001, API-012 | Pending |
| [ADMIN-014](tasks/ADMIN-014.md) | Review moderation | P2 | ADMIN-001, API-011 | Pending |
| [ADMIN-015](tasks/ADMIN-015.md) | Staff and audit | P1 | ADMIN-001, API-003 | Pending |
| [ADMIN-016](tasks/ADMIN-016.md) | Notification center | P1 | ADMIN-001, JOB-003 | Pending |
| [ADMIN-017](tasks/ADMIN-017.md) | Store settings | P1 | ADMIN-015, API-012 | Pending |
| [ADMIN-018](tasks/ADMIN-018.md) | Reports | P2 | ADMIN-003, JOB-005 | Pending |
| [API-001](tasks/API-001.md) | Account lifecycle | P0 | BASE-006 | Pending |
| [API-002](tasks/API-002.md) | Catalog contract | P1 | BASE-006 | Pending |
| [API-003](tasks/API-003.md) | Operator authorization | P0 | API-001 | Pending |
| [API-004](tasks/API-004.md) | Saved items | P1 | API-001, API-002 | Pending |
| [API-005](tasks/API-005.md) | Basket consistency | P1 | API-001, API-002 | Pending |
| [API-006](tasks/API-006.md) | Checkout transaction | P0 | API-005, API-014 | Pending |
| [API-007](tasks/API-007.md) | Payment integrity | P0 | API-006 | Pending |
| [API-008](tasks/API-008.md) | Order lifecycle | P1 | API-007 | Pending |
| [API-009](tasks/API-009.md) | Delivery privacy | P1 | API-008 | Pending |
| [API-010](tasks/API-010.md) | Discount engine | P1 | API-006 | Pending |
| [API-011](tasks/API-011.md) | Reviews | P2 | API-008 | Pending |
| [API-012](tasks/API-012.md) | Store content | P1 | API-003 | Pending |
| [API-013](tasks/API-013.md) | Reporting contract | P2 | API-008, API-015 | Pending |
| [API-014](tasks/API-014.md) | Inventory safeguards | P0 | API-002 | Pending |
| [API-015](tasks/API-015.md) | Refund ledger | P1 | API-008, API-003 | Pending |
| [API-016](tasks/API-016.md) | API contracts | P1 | API-003, API-006 | Pending |
| [API-017](tasks/API-017.md) | Gateway hardening | P1 | BASE-006 | Pending |
| [JOB-001](tasks/JOB-001.md) | Queue decision | P1 | BASE-006 | Pending |
| [JOB-002](tasks/JOB-002.md) | Reliable dispatch | P1 | JOB-001, API-008 | Pending |
| [JOB-003](tasks/JOB-003.md) | Notification workers | P1 | JOB-002 | Pending |
| [JOB-004](tasks/JOB-004.md) | Reservation schedule | P1 | API-014, JOB-001 | Pending |
| [JOB-005](tasks/JOB-005.md) | Report jobs | P2 | JOB-002, API-013 | Pending |
| [JOB-006](tasks/JOB-006.md) | Payment reconciliation | P1 | JOB-002, API-007 | Pending |
| [JOB-007](tasks/JOB-007.md) | Worker operations | P1 | JOB-003, JOB-004, JOB-006 | Pending |
| [DOCKER-001](tasks/DOCKER-001.md) | Development isolation | P1 | BASE-006 | Pending |
| [DOCKER-002](tasks/DOCKER-002.md) | Image hygiene | P1 | DOCKER-001 | Pending |
| [DOCKER-003](tasks/DOCKER-003.md) | Startup and migration | P1 | DOCKER-002 | Pending |
| [DOCKER-004](tasks/DOCKER-004.md) | Frontend networking | P1 | DOCKER-002 | Pending |
| [DOCKER-005](tasks/DOCKER-005.md) | Worker profile | P1 | DOCKER-003, JOB-003, JOB-004 | Pending |
| [K8S-001](tasks/K8S-001.md) | Overlay separation | P1 | DOCKER-003 | Pending |
| [K8S-002](tasks/K8S-002.md) | Secret delivery | P1 | K8S-001 | Pending |
| [K8S-003](tasks/K8S-003.md) | Network and ingress | P1 | K8S-002, API-017 | Pending |
| [K8S-004](tasks/K8S-004.md) | Data durability | P1 | K8S-002 | Pending |
| [K8S-005](tasks/K8S-005.md) | Rollout safety | P1 | K8S-003, K8S-004 | Pending |
| [K8S-006](tasks/K8S-006.md) | Worker deployments | P1 | K8S-005, DOCKER-005, JOB-007 | Pending |
| [OPS-001](tasks/OPS-001.md) | Telemetry | P1 | JOB-003, API-017 | Pending |
| [OPS-002](tasks/OPS-002.md) | Alerts and response | P1 | OPS-001, JOB-007 | Pending |
| [OPS-003](tasks/OPS-003.md) | Security review | P0 | API-016, API-017, ADMIN-015 | Pending |
| [OPS-004](tasks/OPS-004.md) | Customer journey | P1 | WEB-006, WEB-013, WEB-014, WEB-015, WEB-017, WEB-009, WEB-004, WEB-002 | Pending |
| [OPS-005](tasks/OPS-005.md) | Operations journey | P1 | ADMIN-002, ADMIN-005, ADMIN-006, ADMIN-009, ADMIN-010, ADMIN-011, ADMIN-012, ADMIN-013, ADMIN-014, ADMIN-016, ADMIN-017, ADMIN-018 | Pending |
| [OPS-006](tasks/OPS-006.md) | Accessibility and visual review | P2 | OPS-004, OPS-005, UI-004 | Pending |
| [OPS-007](tasks/OPS-007.md) | Performance and resilience | P1 | OPS-004, OPS-005, OPS-002 | Pending |
| [OPS-008](tasks/OPS-008.md) | Release pipeline | P1 | BASE-007, K8S-006, DOCKER-004, OPS-003 | Pending |
| [OPS-009](tasks/OPS-009.md) | Staging rehearsal | P1 | OPS-008, OPS-006, OPS-007, BASE-005 | Pending |
| [OPS-010](tasks/OPS-010.md) | Owner release handoff | P1 | OPS-009 | Pending |
