"""Blue IOC detection: build ONE indicator catalog that alerts on every compromised
host with zero false positives.

Unlike `ir.py` (which remediates one scenario), this grades a detection catalog across
all four compromised-host scenarios at once: for each, the IOCs you would alert on must
exactly match the malicious artifacts - no missed indicator, no benign over-alert.

IOC id format (same as ir.py): pid:<n>, persist:<id>, conn:<id>, hosts:<domain>,
defense:<name>.

  python detect.py --answers catalog.json

catalog.json: {"ransomware": ["pid:4821", ...], "trojan": [...], "botnet": [...], "worm": [...]}
Exit 0 = every scenario fully detected with no false positives, 1 = not.
"""

import argparse
import json
import sys

from host import build_host
from ir import malicious_ids

SCENARIOS = ("ransomware", "trojan", "botnet", "worm")


def grade(catalog):
    lines = []
    passed = True
    for scenario in SCENARIOS:
        truth = malicious_ids(build_host(scenario))
        got = set(catalog.get(scenario, []))
        missed, false_pos = truth - got, got - truth
        if missed or false_pos:
            passed = False
        lines.append(f"{scenario}: missed {sorted(missed) or 'none'}; "
                     f"false positives {sorted(false_pos) or 'none'}")
    return passed, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--answers", required=True)
    args = parser.parse_args()
    with open(args.answers, encoding="utf-8-sig") as handle:
        catalog = json.load(handle)
    passed, lines = grade(catalog)
    print("\n".join(lines))
    print("PASS" if passed else "FAIL")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
