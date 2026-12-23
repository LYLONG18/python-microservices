# Local development configuration

Nine private files were created from the relevant settings and templates. Each is ignored by Git. Never paste resolved Compose output or these files into tickets. On a new checkout regenerate independent high-entropy Django keys per service and one shared JWT key and internal service key, plus a random Postgres administrator password. Keep these separate across environments. No Bakong or KHQR entries were added. Existing templates and source defaults remain intact.

| File or group | Local settings |
|---|---|
| infrastructure/docker/.env | Postgres on host 5433, Nginx on 80, one signed-token key and one internal key mirrored to services, separate Django keys. Demo verification off |
| apps/web/.env | Browser and host server use http://localhost/api/v1 and site http://localhost:3000. Demo payment UI off |
| apps/admin/.env | Same gateway and storefront URL. Admin dev server runs on 3001 |
| backend/services/{user,product,order,payment,notification}-service/.env | Host ports 8001 through 8005 in that order. Postgres at 127.0.0.1 port 5433. Each role matches infrastructure/postgres/init/01-init-databases.sql. Host service calls use loopback |
| backend/ecommerce-django-backend/.env | Legacy template values and generated key. config/settings.py hardcodes key, debug, hosts, tax and exchange rate. Keep isolated until BASE-005 |

## Start and verify

Use the repo root, Docker Desktop with Linux containers, Node and pnpm 10.30.0. Use disposable development data on a trusted machine. Default Compose publishes multiple ports, so avoid public networks. Check that the listed ports are free. PostgreSQL init scripts run only on first volume creation. Reconcile existing credentials with the volume owner before using existing data. Never delete a volume to resolve a login error.

```powershell
docker compose -f infrastructure/docker/docker-compose.yml --profile all config --quiet
docker compose -f infrastructure/docker/docker-compose.yml --profile all up -d --build
docker compose -f infrastructure/docker/docker-compose.yml --profile all ps
Invoke-RestMethod http://localhost/health/
```

Check each service health endpoint on its host port as well. For Next hot reload omit the profile at startup and run pnpm install --frozen-lockfile then pnpm dev:web and pnpm dev:admin in separate shells. Container server-side calls use http://gateway/api/v1 and service DNS on port 8000. Host files are for processes outside containers. Avoid running host and container copies on identical ports. Rebuild clients after changing NEXT_PUBLIC values.

## Limits

Google OAuth, Search Console, SMTP and Telegram require real owner values. Credentials are blank. Mail host is a local placeholder, with no mail catcher deployed. Map styles and OSRM use app defaults until a provider is chosen. Production needs approved endpoints, domains, secrets, restricted CORS and TLS. Service-level database passwords are fixed by Compose and SQL. Rotate them together under DOCKER-001. Host CORS is restricted to the two apps where supported. Compose only forwards variables explicitly listed in its YAML. Debug defaults require a separate production profile.

Neither local file generation nor demo verification being off removes existing Bakong fallback strings from source or Compose. Avoid provider calls and use mocked payment tests. The Kubernetes local overlay enables demo verification independently of Compose.
