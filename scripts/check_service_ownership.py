"""Compare Django route resolution offline. Run from the repository root."""
import json
import os
import re
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
LEGACY = BACKEND / "ecommerce-django-backend"
SERVICES = BACKEND / "services"
ROUTES = {
    "user": "auth/register auth/login auth/google auth/refresh users/me users/1 addresses addresses/1",
    "product": "catalog/categories catalog/products catalog/products/sample-slug",
    "order": "cart cart/items cart/items/1 orders/shipping-methods orders/checkout orders/ORD-1",
    "payment": "payments/00000000-0000-4000-8000-000000000001/status payments/00000000-0000-4000-8000-000000000001/verify payments/khqr/generate",
}


def inspect_routes():
    # Isolate each project's apps and config modules and avoid reading local .env files.
    from unittest.mock import patch
    import django
    from django.urls import resolve, Resolver404

    sys.path.insert(0, str(Path.cwd()))
    with patch("dotenv.load_dotenv"):
        django.setup()
    methods = {}
    for path in json.loads(sys.argv[2]):
        try:
            view = resolve(path).func
        except Resolver404:
            methods[path] = []
            continue
        actions = getattr(view, "actions", None)
        methods[path] = [m for m in ("get", "post", "put", "patch", "delete")
                         if (m in actions if actions is not None else hasattr(view.cls, m))]
    print(json.dumps(methods))


def inspect_project(folder, paths):
    env = dict(os.environ, DJANGO_SETTINGS_MODULE="config.settings", TESTING="True", APP_ENV="local")
    output = subprocess.check_output(
        [sys.executable, "-B", str(Path(__file__).resolve()), "--inspect", json.dumps(paths)],
        cwd=folder, env=env, text=True,
    )
    return json.loads(output.strip().splitlines()[-1])


def routes_to(gateway, prefix, owner):
    block = re.search(r"location\s+" + re.escape(prefix) + r"\s*\{([^}]*)", gateway)
    return block and f"proxy_pass http://{owner}_service{prefix};" in block.group(1)


def main():
    groups = {k: [f"/api/v1/{path}/" for path in v.split()] for k, v in ROUTES.items()}
    legacy = inspect_project(LEGACY, sum(groups.values(), []))
    gateway = (BACKEND / "api-gateway/nginx.conf").read_text(encoding="utf-8")
    failures = []
    for owner, paths in groups.items():
        target = inspect_project(SERVICES / f"{owner}-service", paths)
        for path in paths:
            prefix = "/".join(path.split("/")[:4]) + "/"
            if not legacy[path] or not set(legacy[path]).issubset(target[path]) or not routes_to(gateway, prefix, owner):
                failures.append(path)
            print(owner, path, ",".join(legacy[path]), "->", ",".join(target[path]))
    listing = "/api/v1/notifications/"
    create = "/internal/notifications/"
    notifications = inspect_project(SERVICES / "notification-service", [listing, create])
    if ("get" not in notifications[listing] or "post" not in notifications[create]
            or not routes_to(gateway, listing, "notification")):
        failures.append("notification routes")
    fixture = "apps/catalog/management/commands/seed_data.json"
    data = (LEGACY / fixture).read_bytes()
    if data != (SERVICES / "product-service" / fixture).read_bytes():
        failures.append("catalog seed mismatch")
    print(len(json.loads(data)), "catalog seed records")
    if failures:
        raise SystemExit(f"Review migration gaps: {failures}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--inspect"]:
        inspect_routes()
    else:
        main()
