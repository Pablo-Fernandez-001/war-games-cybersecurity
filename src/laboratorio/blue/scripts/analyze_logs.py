import json
import sys
from collections import Counter
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: analyze_logs.py <events.jsonl>")

    path = Path(sys.argv[1])
    counts = Counter()
    alerts = []
    with path.open(encoding="utf-8") as events:
        for line_number, line in enumerate(events, start=1):
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise SystemExit(f"Invalid JSON on line {line_number}: {error}")
            event = record.get("event")
            if not isinstance(event, str):
                raise SystemExit(f"Missing valid event field on line {line_number}")
            counts[event] += 1
            if event == "simulated_sensitive_read":
                alerts.append(
                    {
                        "line": line_number,
                        "alert": "simulated sensitive read",
                        "path": record.get("path", "(no path)"),
                        "label": record.get("label", "SYNTHETIC"),
                    }
                )

    print("Synthetic event summary:")
    for event, total in sorted(counts.items()):
        print(f"  {event}: {total}")
    print(f"Training alerts: {len(alerts)}")
    for alert in alerts:
        print(
            f"  line {alert['line']}: {alert['alert']} "
            f"({alert['path']}; {alert['label']})"
        )


if __name__ == "__main__":
    main()
