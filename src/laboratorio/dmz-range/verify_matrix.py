import argparse
import json
import time
import urllib.error
import urllib.request


TARGETS = {
    "practice": "http://127.0.0.1:8084",
    "reference": "http://127.0.0.1:8085",
}
CASES = (
    ("health", "/health", None, 200, 200),
    ("owner", "/record", "training-owner", 200, 200),
    ("cross-owner", "/record", "analyst", 200, 403),
    ("anonymous", "/record", None, 200, 403),
)


def status_for(url, identity, trace_id):
    headers = {"X-Training-Trace": trace_id}
    if identity is not None:
        headers["X-Training-Identity"] = identity
    request = urllib.request.Request(url, headers=headers, method="GET")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    for attempt in range(20):
        try:
            with opener.open(request, timeout=1) as response:
                return response.status
        except urllib.error.HTTPError as error:
            status = error.code
            error.close()
            if status != 502 or attempt == 19:
                return status
        except urllib.error.URLError as error:
            if attempt == 19:
                raise RuntimeError(f"Fixed loopback target is unavailable: {url}") from error
        time.sleep(0.25)
    raise RuntimeError(f"Fixed loopback target is unavailable: {url}")


def run_matrix(mode):
    targets = TARGETS if mode == "full" else {"practice": TARGETS["practice"]}
    results = []
    for label, path, identity, practice_expected, reference_expected in CASES:
        for target, base_url in targets.items():
            expected = practice_expected if target == "practice" else reference_expected
            trace_id = f"dmz-{label}"
            status = status_for(f"{base_url}{path}", identity, trace_id)
            row = {
                "target": target,
                "case": label,
                "status": status,
                "expected": expected,
                "label": "SYNTHETIC",
            }
            results.append(row)
    return results


def main():
    parser = argparse.ArgumentParser(description="Verifica solo los objetivos loopback fijos del DMZ lab.")
    parser.add_argument("--mode", choices=("practice", "full"), required=True)
    args = parser.parse_args()
    results = run_matrix(args.mode)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0 if all(row["status"] == row["expected"] for row in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
