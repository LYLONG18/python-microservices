"""Check the guest probe against Django in memory without starting Docker."""
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

from probe_guest_cart import probe

ROOT = Path(__file__).resolve().parents[1]


def setup(service):
    folder = ROOT / "backend/services" / f"{service}-service"
    sys.path.insert(0, str(folder))
    os.environ.update(DJANGO_SETTINGS_MODULE="config.settings", APP_ENV="local",
                      TESTING="True", DJANGO_ALLOWED_HOSTS="testserver")
    import django
    from django.conf import settings
    from django.core.management import call_command
    from django.test import Client

    with patch("dotenv.load_dotenv"):
        settings.DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
        django.setup()
    call_command("migrate", interactive=False, verbosity=0)
    return Client()


def catalog():
    from django.core.management import call_command
    from io import StringIO

    client = setup("product")
    call_command("seed_catalog", stdout=StringIO())
    path = "catalog/products/"
    listing = client.get("/api/v1/" + path).json()
    data = {path: listing}
    for product in listing["results"]:
        detail = path + product["slug"] + "/"
        data[detail] = client.get("/api/v1/" + detail).json()
    print(json.dumps(data))


def test_guest():
    output = subprocess.check_output([sys.executable, __file__, "--catalog"], text=True)
    responses = json.loads(output.splitlines()[-1])
    client = setup("order")

    def call(path, session, payload=None):
        if path in responses:
            return responses[path]
        headers = {"X-Session-Key": session}
        if payload is None:
            return client.get("/api/v1/" + path, headers=headers).json()
        response = client.post("/api/v1/" + path, payload, content_type="application/json", headers=headers)
        if response.status_code != 201:
            raise RuntimeError(f"Unexpected cart response {response.status_code}")
        return response.json()

    probe(call)


if __name__ == "__main__":
    if sys.argv[1:] == ["--catalog"]:
        catalog()
    else:
        test_guest()
