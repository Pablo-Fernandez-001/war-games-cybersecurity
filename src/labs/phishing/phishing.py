"""Social-engineering defense: analyze synthetic phishing emails (no kits, no sending).

Fixed, synthetic emails — two phishing, one legitimate — for defensive analysis only.
There is nothing here that sends mail, harvests credentials, or targets a real person.
You extract the indicators and design controls; the grader scores your work.

  python phishing.py --show                  # print the emails (no labels/indicators)
  python phishing.py --verdict answers.json  # Blue: which are phishing + the indicators
  python phishing.py --controls answers.json # Purple: controls that cover the indicators

Exit 0 = objective met, 1 = not met.
"""

import argparse
import json
import sys

EMAILS = [
    {
        "id": "e1",
        "from": "IT Support <it-support@secure-micr0soft.example>",
        "reply_to": "it-support@secure-micr0soft.example",
        "subject": "URGENT: verify your account within 24 hours or it will be closed",
        "attachment": None,
        "body": ("We detected unusual sign-in activity. Confirm your password now at "
                 "http://micr0soft-login.example/verify to avoid suspension."),
        "_phishing": True,
        "_indicators": ["e1:lookalike_domain", "e1:urgency",
                        "e1:credential_request", "e1:link_mismatch"],
    },
    {
        "id": "e2",
        "from": "CEO <ceo@example.com>",
        "reply_to": "ceo.private.payments@gmail-example.example",
        "subject": "Quick favor - need this done now",
        "attachment": "invoice_87213.html",
        "body": ("I'm in a meeting and need you to process an urgent wire transfer. "
                 "Open the attached invoice and buy gift cards if the wire fails. Keep this confidential."),
        "_phishing": True,
        "_indicators": ["e2:reply_to_mismatch", "e2:urgency",
                        "e2:unexpected_attachment", "e2:financial_pretext"],
    },
    {
        "id": "e3",
        "from": "Calendar <calendar@example.com>",
        "reply_to": "calendar@example.com",
        "subject": "Meeting invitation: Q4 planning on Tuesday",
        "attachment": None,
        "body": "You have been invited to the Q4 planning meeting. Open your calendar to accept.",
        "_phishing": False,
        "_indicators": [],
    },
]

REQUIRED_CONTROLS = {
    "dmarc_spf_dkim",
    "link_rewriting_or_url_sandboxing",
    "attachment_sandboxing",
    "mfa_phishing_resistant",
    "user_reporting_button",
    "awareness_training",
}


def _ground_phishing():
    return {e["id"] for e in EMAILS if e["_phishing"]}


def _ground_indicators():
    return {ind for e in EMAILS for ind in e["_indicators"]}


def public():
    return [{k: v for k, v in e.items() if not k.startswith("_")} for e in EMAILS]


def grade_verdict(answer):
    phishing = set(answer.get("phishing", []))
    indicators = set(answer.get("indicators", []))
    gp, gi = _ground_phishing(), _ground_indicators()
    lines = [
        "phishing emails: " + ("correct" if phishing == gp else f"wrong (expected {sorted(gp)})"),
        "indicators missed: " + (", ".join(sorted(gi - indicators)) or "none"),
        "indicators over-claimed: " + (", ".join(sorted(indicators - gi)) or "none"),
    ]
    return phishing == gp and indicators == gi, lines


def grade_controls(answer):
    controls = set(answer.get("controls", []))
    missing = REQUIRED_CONTROLS - controls
    lines = ["controls missing: " + (", ".join(sorted(missing)) or "none")]
    return not missing, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--verdict")
    parser.add_argument("--controls")
    args = parser.parse_args()
    if args.show or (not args.verdict and not args.controls):
        print(json.dumps(public(), indent=2))
        if not args.verdict and not args.controls:
            return
    path = args.verdict or args.controls
    with open(path, encoding="utf-8") as handle:
        answer = json.load(handle)
    passed, lines = (grade_verdict if args.verdict else grade_controls)(answer)
    print("\n".join(lines))
    print("PASS" if passed else "FAIL")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
