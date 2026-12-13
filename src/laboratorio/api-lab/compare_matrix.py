import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


TARGETS = (
    ("practice", "http://127.0.0.1:8082", (200, 200, 200, 401)),
    ("reference", "http://127.0.0.1:8083", (200, 403, 200, 401)),
)
CASES = (
    ("alice", "LAB-TOKEN-ALICE"),
    ("bob", "LAB-TOKEN-ALICE"),
    ("bob", "LAB-TOKEN-BOB"),
    ("alice", ""),
)


def status_for(base_url, record_id, token):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    request = Request(f"{base_url}/api/records/{record_id}", headers=headers)
    try:
        with urlopen(request, timeout=3) as response:
            return response.status
    except HTTPError as error:
        status = error.code
        error.close()
        return status
    except URLError as error:
        raise SystemExit(f"Local target is not responding ({base_url}): {error.reason}")


def main():
    failed = False
    for name, base_url, expected in TARGETS:
        observed = [
            status_for(base_url, record_id, token)
            for record_id, token in CASES
        ]
        passed = tuple(observed) == expected
        print(
            json.dumps(
                {
                    "target": name,
                    "observed": observed,
                    "expected": expected,
                    "passed": passed,
                    "label": "SYNTHETIC",
                }
            )
        )
        failed = failed or not passed
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
