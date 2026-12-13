import json
import sys
from collections import Counter
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Uso: analyze_logs.py <archivo-jsonl>")

    path = Path(sys.argv[1])
    counts = Counter()
    alerts = []
    with path.open(encoding="utf-8") as events:
        for line_number, line in enumerate(events, start=1):
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise SystemExit(f"JSON inválido en línea {line_number}: {error}")
            event = record.get("event")
            if not isinstance(event, str):
                raise SystemExit(f"Falta un campo event válido en línea {line_number}")
            counts[event] += 1
            if event == "simulated_sensitive_read":
                alerts.append(
                    {
                        "line": line_number,
                        "alert": "lectura sensible simulada",
                        "path": record.get("path", "(sin ruta)"),
                        "label": record.get("label", "SYNTHETIC"),
                    }
                )

    print("Resumen de eventos sintéticos:")
    for event, total in sorted(counts.items()):
        print(f"  {event}: {total}")
    print(f"Alertas de entrenamiento: {len(alerts)}")
    for alert in alerts:
        print(
            f"  línea {alert['line']}: {alert['alert']} "
            f"({alert['path']}; {alert['label']})"
        )


if __name__ == "__main__":
    main()
