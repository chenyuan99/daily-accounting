import tomllib
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase, override_settings


class RailwayHealthCheckTests(SimpleTestCase):
    @override_settings(DEBUG=False, ALLOWED_HOSTS=["healthcheck.railway.app"])
    def test_configured_path_is_public_and_database_independent(self):
        with (Path(settings.BASE_DIR) / "railway.toml").open("rb") as config:
            path = tomllib.load(config)["deploy"]["healthcheckPath"]

        response = self.client.get(path, HTTP_HOST="healthcheck.railway.app")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
