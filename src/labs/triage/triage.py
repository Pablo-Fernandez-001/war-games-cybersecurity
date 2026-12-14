"""Malware triage: classify a synthetic sample from its behavior report (no real binary).

A fixed, synthetic "sandbox report" of observed behaviors and extracted strings. You
triage it: name the family and list its capabilities, without over-classifying on a
single ambiguous signal. Nothing here is executable malware; it is a text report.

  python triage.py --show                 # print the behavior report
  python triage.py --answers answers.json # grade your triage

Exit 0 = correct family and capability set, 1 = not.
"""

import argparse
import json
import sys

REPORT = {
    "sample": "SYNTHETIC-sample-7f3a (behavior report only; no binary distributed)",
    "static_strings": [
        "CryptEncrypt", "CryptDeriveKey", "READ_ME_RECOVER.txt",
        "vssadmin.exe delete shadows /all /quiet", "*.locked",
        "Software\\Microsoft\\Windows\\CurrentVersion\\Run",
    ],
    "observed_behavior": [
        "Enumerated user documents and rewrote them with extension .locked",
        "Called CryptDeriveKey then CryptEncrypt in a tight loop over many files",
        "Executed vssadmin to delete Volume Shadow Copies",
        "Wrote READ_ME_RECOVER.txt into every affected directory",
        "Created a registry Run value for persistence across reboot",
        "Read the system locale and current time (benign environment check)",
        "Opened a single SMB connection to a file share (ambiguous: also normal file access)",
    ],
    "label": "SYNTHETIC",
}

FAMILY = "ransomware"
# Capabilities the evidence clearly supports. NOT self_propagation: one SMB connection
# is ambiguous and does not prove worm-like spreading.
CAPABILITIES = {"file_encryption", "inhibit_recovery", "persistence", "ransom_note"}


def grade(answer):
    family = (answer.get("family") or "").strip().lower()
    caps = set(answer.get("capabilities", []))
    lines = [
        "family: " + ("correct" if family == FAMILY else f"wrong (expected {FAMILY})"),
        "capabilities missed: " + (", ".join(sorted(CAPABILITIES - caps)) or "none"),
        "capabilities over-claimed: " + (", ".join(sorted(caps - CAPABILITIES)) or "none"),
    ]
    return family == FAMILY and caps == CAPABILITIES, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--answers")
    args = parser.parse_args()
    if args.show or not args.answers:
        print(json.dumps(REPORT, indent=2))
        if not args.answers:
            return
    with open(args.answers, encoding="utf-8") as handle:
        answer = json.load(handle)
    passed, lines = grade(answer)
    print("\n".join(lines))
    print("PASS" if passed else "FAIL")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
