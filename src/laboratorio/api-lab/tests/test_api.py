import importlib.util
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"
SPEC = importlib.util.spec_from_file_location("api_lab_app", APP_PATH)
APP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(APP)


class AuthorizationMatrixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servers = [
            APP.make_server(secure=False),
            APP.make_server(secure=True),
        ]
        cls.threads = [
            threading.Thread(target=server.serve_forever, daemon=True)
            for server in cls.servers
        ]
        for thread in cls.threads:
            thread.start()

    @classmethod
    def tearDownClass(cls):
        for server in cls.servers:
            server.shutdown()
            server.server_close()
        for thread in cls.threads:
            thread.join(timeout=2)

    def request_status(self, server, record_id, token):
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        request = Request(
            f"http://127.0.0.1:{server.server_port}/api/records/{record_id}",
            headers=headers,
        )
        try:
            with urlopen(request) as response:
                return response.status
        except HTTPError as error:
            status = error.code
            error.close()
            return status

    def test_practice_target_exposes_only_the_deliberate_cross_owner_case(self):
        practice, _reference = self.servers
        self.assertEqual(self.request_status(practice, "alice", "LAB-TOKEN-ALICE"), 200)
        self.assertEqual(self.request_status(practice, "bob", "LAB-TOKEN-ALICE"), 200)
        self.assertEqual(self.request_status(practice, "bob", "LAB-TOKEN-BOB"), 200)
        self.assertEqual(self.request_status(practice, "alice", ""), 401)

    def test_reference_denies_cross_owner_access(self):
        _practice, reference = self.servers
        self.assertEqual(self.request_status(reference, "alice", "LAB-TOKEN-ALICE"), 200)
        self.assertEqual(self.request_status(reference, "bob", "LAB-TOKEN-ALICE"), 403)
        self.assertEqual(self.request_status(reference, "bob", "LAB-TOKEN-BOB"), 200)
        self.assertEqual(self.request_status(reference, "alice", ""), 401)


if __name__ == "__main__":
    unittest.main()
