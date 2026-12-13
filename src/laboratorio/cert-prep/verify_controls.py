import argparse
import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


PRACTICE_CASES = (
    ("web_config", "http://127.0.0.1:8080/public-config", "", 200, 404),
    ("api_owner", "http://127.0.0.1:8082/api/records/alice", "LAB-TOKEN-ALICE", 200, 200),
    ("api_cross_owner", "http://127.0.0.1:8082/api/records/bob", "LAB-TOKEN-ALICE", 200, 403),
    ("api_anonymous", "http://127.0.0.1:8082/api/records/alice", "", 401, 401),
)

REFERENCE_CASES = (
    ("web_config_reference", "http://127.0.0.1:8081/public-config", "", 404, 404),
    ("api_owner_reference", "http://127.0.0.1:8083/api/records/alice", "LAB-TOKEN-ALICE", 200, 200),
    ("api_cross_reference", "http://127.0.0.1:8083/api/records/bob", "LAB-TOKEN-ALICE", 403, 403),
    ("api_anonymous_reference", "http://127.0.0.1:8083/api/records/alice", "", 401, 401),
)


def status_for(url, token):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    request = Request(url, headers=headers)
    try:
        with urlopen(request, timeout=3) as response:
            return response.status
    except HTTPError as error:
        status = error.code
        error.close()
        return status
    except URLError as error:
        raise RuntimeError(f"No responde el servicio local {url}: {error.reason}") from error


def run_cases(cases):
    all_passed = True
    for name, url, token, observed_expected, secure_expected in cases:
        observed = status_for(url, token)
        passed = observed == observed_expected
        all_passed = all_passed and passed
        print(
            json.dumps(
                {
                    "case": name,
                    "observed": observed,
                    "lab_expected": observed_expected,
                    "secure_expected": secure_expected,
                    "passed": passed,
                    "label": "SYNTHETIC",
                }
            )
        )
    return all_passed


def main():
    parser = argparse.ArgumentParser(description="Matriz fija de controles del laboratorio local.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--practice", action="store_true", help="Comprueba solo los dos servicios de práctica.")
    group.add_argument("--full", action="store_true", help="Compara práctica y referencia endurecida.")
    args = parser.parse_args()

    try:
        cases = PRACTICE_CASES + REFERENCE_CASES if args.full else PRACTICE_CASES
        raise SystemExit(0 if run_cases(cases) else 1)
    except RuntimeError as error:
        raise SystemExit(str(error)) from error


if __name__ == "__main__":
    main()
