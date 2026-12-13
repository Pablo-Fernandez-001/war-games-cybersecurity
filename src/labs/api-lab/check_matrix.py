import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


BASE_URL = "http://127.0.0.1:8082"
CASES = (
    ("alice", "LAB-TOKEN-ALICE", 200),
    ("bob", "LAB-TOKEN-ALICE", 403),
    ("bob", "LAB-TOKEN-BOB", 200),
    ("alice", "", 401),
)


def check_case(record_id, token, expected_status):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    request = Request(f"{BASE_URL}/api/records/{record_id}", headers=headers)
    try:
        with urlopen(request, timeout=3) as response:
            status = response.status
            body = json.loads(response.read())
    except HTTPError as error:
        status = error.code
        error.close()
        body = {}
    except URLError as error:
        raise SystemExit(f"Local service is not responding at {BASE_URL}: {error.reason}")

    passed = status == expected_status
    print(
        json.dumps(
            {
                "record": record_id,
                "status": status,
                "expected": expected_status,
                "passed": passed,
                "label": "SYNTHETIC",
            }
        )
    )
    return passed, body


def main():
    passed_all = True
    for record_id, token, expected in CASES:
        passed, _body = check_case(record_id, token, expected)
        passed_all = passed_all and passed
    raise SystemExit(0 if passed_all else 1)


if __name__ == "__main__":
    main()
