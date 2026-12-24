"""Run from repo root with python -m unittest scripts.test_environment."""
import os
import runpy
import secrets
import unittest
from pathlib import Path
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured

ROOT = Path(__file__).resolve().parents[1]
SERVICES = sorted((ROOT / "backend/services").glob("*-service"))
PUBLIC = {
    "web": "NEXT_PUBLIC_MAP_STYLE_URL NEXT_PUBLIC_GOOGLE_CLIENT_ID NEXT_PUBLIC_GOOGLE_SITE_VERIFICATION",
    "admin": "NEXT_PUBLIC_ADMIN_MAP_STYLE_URL",
}


def example(folder):
    pairs = {}
    for raw in (folder / ".env.example").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        key, sep, value = raw.partition("=")
        if not sep or key in pairs:
            raise ValueError(f"Invalid or duplicate key in {folder.name}: {key}")
        pairs[key] = value.strip()
    return pairs


class EnvironmentContract(unittest.TestCase):
    def test_examples_and_build_inputs(self):
        docker = ROOT / "infrastructure/docker"
        compose = (docker / "docker-compose.yml").read_text()
        env = example(docker)
        self.assertEqual(len(SERVICES), 5)
        for service in SERVICES:
            local = example(service)
            required = "APP_ENV DJANGO_DEBUG DJANGO_SECRET_KEY DJANGO_ALLOWED_HOSTS DB_NAME DB_USER DB_PASSWORD DB_HOST DB_PORT JWT_SECRET_KEY INTERNAL_SERVICE_KEY"
            self.assertFalse(set(required.split()) - local.keys(), service.name)
            self.assertIn(service.name.split("-")[0].upper() + "_SERVICE_SECRET_KEY", env)
        for key in "APP_ENV DJANGO_DEBUG DJANGO_ALLOWED_HOSTS POSTGRES_PASSWORD JWT_SECRET_KEY INTERNAL_SERVICE_KEY SMTP_HOST SMTP_PORT".split():
            self.assertIn(key, env)
            self.assertIn("$" + "{" + key, compose)
        for app, keys in PUBLIC.items():
            folder = ROOT / "apps" / app
            local = example(folder)
            self.assertIn("NEXT_PUBLIC_API_URL", local)
            for key in keys.split():
                self.assertEqual(local[key], "")
                self.assertEqual(env[key], "")
                self.assertIn("ARG " + key, (folder / "Dockerfile").read_text())
                self.assertIn(key + ": ${" + key, compose)
        for service, keys in {
            "user": "GOOGLE_CLIENT_ID GOOGLE_CLIENT_SECRET",
            "notification": "SMTP_USER SMTP_PASSWORD TELEGRAM_BOT_TOKEN TELEGRAM_CHAT_ID",
        }.items():
            local = example(ROOT / "backend/services" / (service + "-service"))
            for key in keys.split():
                self.assertEqual(local[key], "")
                self.assertEqual(env[key], "")
                self.assertIn(key + "=${" + key, compose)
        self.assertIn("OSRM_BASE_URL", example(ROOT / "apps/web"))
        self.assertIn("OSRM_BASE_URL", env)
        self.assertIn("OSRM_BASE_URL=${OSRM_BASE_URL", compose)
        for flag in ("ALLOW_DEMO_PAYMENT_VERIFICATION", "NEXT_PUBLIC_ALLOW_DEMO_PAYMENT"):
            self.assertEqual(env[flag].lower(), "false")

    def test_production_settings(self):
        for service in SERVICES:
            path = service / "config/settings.py"
            env = dict(APP_ENV="production", DJANGO_DEBUG="False",
                       DJANGO_ALLOWED_HOSTS="store.example.com", DB_HOST="postgres",
                       DB_NAME="app", DB_USER="app", DB_PASSWORD=secrets.token_hex(20),
                       DJANGO_SECRET_KEY=secrets.token_hex(32), JWT_SECRET_KEY=secrets.token_hex(32),
                       INTERNAL_SERVICE_KEY=secrets.token_hex(32))
            with self.subTest(service=service.name), patch.dict(os.environ, env, clear=True), patch("dotenv.load_dotenv"):
                runpy.run_path(str(path))
                invalid = dict(DJANGO_DEBUG="True", DJANGO_ALLOWED_HOSTS="*", DB_PASSWORD="user_password",
                               JWT_SECRET_KEY="", DJANGO_SECRET_KEY="", INTERNAL_SERVICE_KEY="",
                               DB_HOST="", CORS_ALLOW_ALL_ORIGINS="true", APP_ENV="prodution")
                for key, value in (("DJANGO_SECRET_KEY", example(service)["DJANGO_SECRET_KEY"]),
                                   ("JWT_SECRET_KEY", env["DJANGO_SECRET_KEY"]),
                                   ("DB_PASSWORD", example(service)["DB_PASSWORD"])):
                    with self.subTest(default=key), patch.dict(os.environ, {key: value}):
                        with self.assertRaises(ImproperlyConfigured):
                            runpy.run_path(str(path))
                if service.name == "payment-service":
                    invalid["ALLOW_DEMO_PAYMENT_VERIFICATION"] = "true"
                for key, value in invalid.items():
                    with self.subTest(key=key), patch.dict(os.environ, {key: value}):
                        with self.assertRaises(ImproperlyConfigured):
                            runpy.run_path(str(path))
