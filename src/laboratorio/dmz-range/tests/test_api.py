import sys
import threading
import unittest
from pathlib import Path
from http.server import ThreadingHTTPServer
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import api
import gateway
from api import record_decision
from verify_matrix import run_matrix


class RecordDecisionTests(unittest.TestCase):
    def test_owner_can_read_in_both_modes(self):
        for mode in ("practice", "secure"):
            with self.subTest(mode=mode):
                status, body = record_decision("training-owner", mode)
                self.assertEqual(status, 200)
                self.assertEqual(body["owner"], "training-owner")
                self.assertEqual(body["label"], "SYNTHETIC")

    def test_practice_reproduces_only_the_fixed_authorization_gap(self):
        status, body = record_decision("analyst", "practice")
        self.assertEqual(status, 200)
        self.assertEqual(body["record"], "SYNTHETIC-ALPHA")

    def test_secure_mode_denies_non_owner_and_anonymous(self):
        for identity in ("analyst", ""):
            with self.subTest(identity=identity):
                status, body = record_decision(identity, "secure")
                self.assertEqual(status, 403)
                self.assertEqual(body["label"], "SYNTHETIC")

    @patch("verify_matrix.status_for")
    def test_full_matrix_has_distinct_practice_and_reference_expectations(self, status_for):
        status_for.side_effect = [200, 200, 200, 200, 200, 403, 200, 403]
        results = run_matrix("full")
        self.assertEqual(
            [row["expected"] for row in results],
            [200, 200, 200, 200, 200, 403, 200, 403],
        )
        self.assertEqual(len(results), 8)


class GatewayIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original_upstream = gateway.UPSTREAM
        cls.api_server = ThreadingHTTPServer(("127.0.0.1", 0), api.Handler)
        cls.api_server.daemon_threads = True
        cls.api_thread = threading.Thread(target=cls.api_server.serve_forever, daemon=True)
        cls.api_thread.start()
        gateway.UPSTREAM = f"http://127.0.0.1:{cls.api_server.server_port}"
        cls.gateway_server = ThreadingHTTPServer(("127.0.0.1", 0), gateway.Handler)
        cls.gateway_server.daemon_threads = True
        cls.gateway_thread = threading.Thread(target=cls.gateway_server.serve_forever, daemon=True)
        cls.gateway_thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.gateway_server.shutdown()
        cls.gateway_server.server_close()
        cls.api_server.shutdown()
        cls.api_server.server_close()
        gateway.UPSTREAM = cls.original_upstream

    def request_status(self, identity):
        headers = {"X-Training-Trace": "unit-test"}
        if identity is not None:
            headers["X-Training-Identity"] = identity
        request = Request(
            f"http://127.0.0.1:{self.gateway_server.server_port}/record",
            headers=headers,
        )
        opener = build_opener(ProxyHandler({}))
        try:
            with opener.open(request, timeout=2) as response:
                return response.status
        except HTTPError as error:
            status = error.code
            error.close()
            return status

    def test_gateway_routes_only_to_the_configured_local_api(self):
        api.MODE = "practice"
        self.assertEqual(self.request_status("analyst"), 200)

    def test_gateway_preserves_hardened_denial(self):
        api.MODE = "secure"
        self.assertEqual(self.request_status("analyst"), 403)
        self.assertEqual(self.request_status("unrecognized-identity"), 403)


if __name__ == "__main__":
    unittest.main()
