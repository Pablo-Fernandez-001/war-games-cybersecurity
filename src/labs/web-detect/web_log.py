"""Detect the vuln-web attacks in a synthetic access log (SIEM-style rule practice).

A fixed, labeled, synthetic HTTP access log containing the Red 32 attacks (SQLi,
path traversal, reflected XSS) buried in benign traffic that includes deliberate
near-misses ("union station", a legit script.js, a filename with dots). You write a
detection ruleset; the grader flags lines and scores precision/recall.

  python web_log.py --show                 # print the log (no labels)
  python web_log.py --rules rules.json     # grade your detection rules

rules.json: {"patterns": ["union select", "' or '", "../", "<script"]}  (matched after URL-decoding)
Exit 0 = recall 1.0 and precision 1.0, else 1.
"""

import argparse
import json
import sys
from urllib.parse import unquote_plus

# (line, is_attack). Attacks carry canonical tokens; benign lines carry near-misses.
LOG = [
    ('127.0.0.1 - - "GET /search?q=widget HTTP/1.1" 200', False),
    ('127.0.0.1 - - "GET /search?q=union+station HTTP/1.1" 200', False),           # near-miss: "union"
    ("127.0.0.1 - - \"GET /search?q=x%25'+UNION+SELECT+name,password+FROM+users+-- HTTP/1.1\" 200", True),
    ('127.0.0.1 - - "GET /assets/script.js HTTP/1.1" 200', False),                 # near-miss: "script"
    ('127.0.0.1 - - "GET /greet?name=%3Cscript%3Ealert(1)%3C/script%3E HTTP/1.1" 200', True),
    ('127.0.0.1 - - "GET /files?name=release-2.0.notes HTTP/1.1" 200', False),     # near-miss: dots
    ('127.0.0.1 - - "GET /files?name=../secret/flag.txt HTTP/1.1" 200', True),
    ('127.0.0.1 - - "GET /api/invoice?id=1 HTTP/1.1" 200', False),
    ('127.0.0.1 - - "GET /greet?name=Pablo HTTP/1.1" 200', False),
    ("127.0.0.1 - - \"GET /search?q=1'+OR+'1'='1 HTTP/1.1\" 200", True),
    ('127.0.0.1 - - "GET /health HTTP/1.1" 200', False),
    ('127.0.0.1 - - "GET /files?name=%2e%2e/secret/flag.txt HTTP/1.1" 200', True), # encoded traversal
]


def flag(line, patterns):
    # Normalize (URL-decode) first, as a real SIEM does, then match.
    low = unquote_plus(line).lower()
    return any(p.lower() in low for p in patterns)


def grade(patterns):
    tp = fp = fn = 0
    missed, false_hits = [], []
    for line, is_attack in LOG:
        hit = flag(line, patterns)
        if is_attack and hit:
            tp += 1
        elif is_attack and not hit:
            fn += 1
            missed.append(line)
        elif not is_attack and hit:
            fp += 1
            false_hits.append(line)
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    lines = [
        f"attacks caught: {tp}/{tp + fn}  (recall {recall:.2f})",
        f"false positives: {fp}  (precision {precision:.2f})",
    ]
    for m in missed:
        lines.append("  MISSED: " + m)
    for f in false_hits:
        lines.append("  FALSE POSITIVE: " + f)
    passed = recall == 1.0 and precision == 1.0
    return passed, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--rules")
    args = parser.parse_args()
    if args.show or not args.rules:
        for line, _ in LOG:
            print(line)
        if not args.rules:
            return
    with open(args.rules, encoding="utf-8") as handle:
        patterns = json.load(handle).get("patterns", [])
    passed, lines = grade(patterns)
    print("\n".join(lines))
    print("PASS" if passed else "FAIL")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
