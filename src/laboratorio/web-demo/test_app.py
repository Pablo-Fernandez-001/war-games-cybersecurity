import importlib.util
import json
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen


APP_PATH = Path(__file__).with_name("app.py")
SPEC = importlib.util.spec_from_file_location("web_demo_app", APP_PATH)
APP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(APP)


class WebDemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servers = [
            APP.make_server("127.0.0.1", 0),
            APP.make_server("127.0.0.1", 0, secure=True),
        ]
        cls.threads = [
            threading.Thread(target=server.serve_forever, daemon=True)
            for server in cls.servers
        ]
        for thread in cls.threads:
            thread.start()
        cls.base_urls = [
            f"http://127.0.0.1:{server.server_port}" for server in cls.servers
        ]

    @classmethod
    def tearDownClass(cls):
        for server in cls.servers:
            server.shutdown()
            server.server_close()
        for thread in cls.threads:
            thread.join(timeout=2)

    def test_training_homepage(self):
        with urlopen(f"{self.base_urls[0]}/") as response:
            self.assertEqual(response.status, 200)
            self.assertIn(b"Synthetic data", response.read())

    def test_config_uses_explicit_fake_value(self):
        with urlopen(f"{self.base_urls[0]}/public-config") as response:
            payload = json.loads(response.read())
        self.assertEqual(payload["example_value"], "DEMO-NOT-A-SECRET")

    def test_health_endpoint(self):
        with urlopen(f"{self.base_urls[0]}/health") as response:
            self.assertEqual(response.read(), b"ok\n")

    def test_unknown_route_returns_404(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(f"{self.base_urls[0]}/not-a-route")
        self.assertEqual(error.exception.code, 404)
        error.exception.close()

    def test_hardened_target_hides_demo_config_and_sets_headers(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(f"{self.base_urls[1]}/public-config")
        self.assertEqual(error.exception.code, 404)
        error.exception.close()
        with urlopen(f"{self.base_urls[1]}/health") as response:
            self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
            self.assertEqual(response.headers["X-Frame-Options"], "DENY")
            self.assertIn("frame-ancestors 'none'", response.headers["Content-Security-Policy"])


if __name__ == "__main__":
    unittest.main()
