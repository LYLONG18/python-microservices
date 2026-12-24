"""Run a disposable nine-service smoke test from the Git index."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
DJANGO = ("user-service", "product-service", "order-service", "payment-service", "notification-service")
SERVICES = (*DJANGO, "postgres", "gateway", "web", "admin")


def validate(config, project):
    services = config["services"]
    if set(services) != set(SERVICES):
        raise RuntimeError("Unexpected Compose service list")
    for name, service in services.items():
        if service.get("ports") or service.get("container_name") or not service.get("healthcheck"):
            raise RuntimeError(f"{name} needs private networking, scoped naming and health checks")
        if "build" in service and service.get("image"):
            raise RuntimeError(f"{name} must use a project-local image")
        if name in DJANGO and service["environment"]["DB_HOST"] != "postgres":
            raise RuntimeError(f"{name} must use the disposable database")
    for kind in ("networks", "volumes"):
        for key, resource in config[kind].items():
            if resource.get("external") or resource["name"] != f"{project}_{key}":
                raise RuntimeError(f"Refusing shared {kind}")
    if not any(v.get("source") == "pgdata" and v["type"] == "volume"
               and v["target"] == "/var/lib/postgresql/data" for v in services["postgres"]["volumes"]):
        raise RuntimeError("Postgres requires a project volume")


def smoke(folder, check_only):
    project = "smoke" + uuid4().hex[:12]
    source = folder / "infrastructure/docker/docker-compose.yml"
    override = folder / "smoke.override.yaml"
    lines = ["services:"]
    for name in SERVICES:
        lines.extend([f"  {name}:", "    container_name: !reset null",
                      "    ports: !reset []", '    restart: "no"'])
        if name in ("web", "admin"):
            lines.append("    image: !reset null")
    override.write_text("\n".join(lines) + "\n", encoding="utf-8")
    # Ignore local provider settings and project overrides. Only tracked files are exported.
    variables = set(re.findall(r"\$\{(\w+)", source.read_text(encoding="utf-8")))
    env = {k: v for k, v in os.environ.items() if k not in variables and not k.startswith("COMPOSE_")}
    env["COMPOSE_DISABLE_ENV_FILE"] = "1"
    command = ["docker", "compose", "-p", project, "-f", str(source), "-f", str(override), "--profile", "all"]

    def compose(*args, capture=False):
        return subprocess.run([*command, *args], cwd=folder, env=env, check=True,
                              stdout=subprocess.PIPE if capture else None, text=True).stdout

    validate(json.loads(compose("config", "--format", "json", capture=True)), project)
    print(f"{project}: isolated nine-service configuration validated", flush=True)
    if check_only:
        return
    try:
        subprocess.run(["docker", "info", "--format", "{{.ServerVersion}}"], check=True, timeout=45)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as error:
        raise SystemExit("Engine unavailable. Start Docker and retry the smoke test.") from error

    def manage(service, *args):
        compose("exec", "-T", service, "python", "manage.py", *args, capture=True)

    try:
        compose("up", "--build", "--wait", "--wait-timeout", "300")
        healthy = compose("ps", "--status", "running", "--services", capture=True)
        if set(healthy.split()) != set(SERVICES):
            raise RuntimeError("Missing running services")
        for service in DJANGO:
            manage(service, "migrate", "--check")
        print("Nine services ready and five migration checks passed", flush=True)
        manage("user-service", "shell", "-c",
               "from django.contrib.auth import get_user_model; assert not get_user_model().objects.exists()")
        manage("user-service", "seed_users")
        manage("product-service", "seed_catalog")
        manage("order-service", "seed_shipping")
        manage("user-service", "shell", "-c",
               "from django.contrib.auth import get_user_model; assert get_user_model().objects.exists()")
        probe = (folder / "scripts/probe_guest_cart.py").read_text(encoding="utf-8")
        compose("exec", "-T", "order-service", "python", "-c", probe)
        manage("payment-service", "shell", "-c",
               "from apps.payments.models import Payment, PaymentTransaction; "
               "assert not Payment.objects.exists() and not PaymentTransaction.objects.exists()")
        print("Disposable seeds verified and payment tables empty")
    finally:
        compose("down", "--volumes", "--rmi", "local", "--timeout", "10")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="Validate isolation without starting Docker")
    args = parser.parse_args()
    cache = ROOT / "node_modules/.cache"
    cache.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache, prefix="ec-smoke-") as temp:
        folder = Path(temp)
        subprocess.run(["git", "checkout-index", "--all", f"--prefix={folder.as_posix()}/"],
                       cwd=ROOT, check=True)
        smoke(folder, args.check_only)


if __name__ == "__main__":
    main()
