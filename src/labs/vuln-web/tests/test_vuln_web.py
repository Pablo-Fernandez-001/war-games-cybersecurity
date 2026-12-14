import sys
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import urlopen

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from app import serve  # noqa: E402


class ModeServer:
    def __init__(self, mode):
        self.server = serve(0, mode)  # ephemeral port
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.server.shutdown()
        self.server.server_close()

    def get(self, path):
        try:
            with urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5) as resp:
                return resp.status, resp.read().decode()
        except HTTPError as err:
            return err.code, err.read().decode()


SQLI = "/search?q=" + quote("x%' UNION SELECT name, password FROM users --", safe="")
TRAVERSAL = "/files?name=" + quote("../secret/flag.txt", safe="")
XSS = "/greet?name=" + quote("<script>x</script>", safe="")


class PracticeIsVulnerable(unittest.TestCase):
    def test_all_four_exploits_work(self):
        with ModeServer("practice") as s:
            self.assertIn("SYNTHETIC-admin-token-7F3A", s.get(SQLI)[1])
            status, body = s.get("/api/invoice?id=2")
            self.assertEqual(status, 200)
            self.assertIn("bob", body)
            self.assertIn("SYNTHETIC-FLAG", s.get(TRAVERSAL)[1])
            self.assertIn("<script>x</script>", s.get(XSS)[1])


class SecureIsPatched(unittest.TestCase):
    def test_all_four_exploits_blocked(self):
        with ModeServer("secure") as s:
            self.assertNotIn("SYNTHETIC-admin-token-7F3A", s.get(SQLI)[1])
            self.assertEqual(s.get("/api/invoice?id=2")[0], 403)
            self.assertNotEqual(s.get(TRAVERSAL)[0], 200)
            self.assertNotIn("<script>x</script>", s.get(XSS)[1])

    def test_secure_still_serves_legitimate_requests(self):
        with ModeServer("secure") as s:
            self.assertEqual(s.get("/api/invoice?id=1")[0], 200)   # alice's own invoice
            self.assertIn("Widget", s.get("/search?q=Widget")[1])  # normal search works
            self.assertIn("Public readme", s.get("/files?name=readme.txt")[1])


if __name__ == "__main__":
    unittest.main()
