**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — B20: Noisy telemetry parser

A correct solution keeps the first record with a unique `event_id`, normalizes all timestamps to UTC, sorts by instant, and separates invalid JSON from records with invalid schema/timestamps.

```python
import json
from datetime import datetime, timezone


def parse_events(lines):
    events = []
    seen = set()
    stats = {
        "read": 0,
        "accepted": 0,
        "duplicates": 0,
        "malformed_json": 0,
        "invalid_records": 0,
    }

    for line in lines:
        stats["read"] += 1
        try:
            record = json.loads(line)
        except json.JSONDecodeError:
            stats["malformed_json"] += 1
            continue

        required = ("event_id", "timestamp", "event", "source")
        if not isinstance(record, dict) or any(
            not isinstance(record.get(key), str) or not record[key]
            for key in required
        ):
            stats["invalid_records"] += 1
            continue

        try:
            parsed = datetime.fromisoformat(
                record["timestamp"].replace("Z", "+00:00")
            )
        except ValueError:
            stats["invalid_records"] += 1
            continue

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        normalized = parsed.astimezone(timezone.utc)

        event_id = record["event_id"]
        if event_id in seen:
            stats["duplicates"] += 1
            continue
        seen.add(event_id)

        record["timestamp"] = normalized.isoformat().replace("+00:00", "Z")
        events.append((normalized, record))

    events.sort(key=lambda item: item[0])
    results = [record for _instant, record in events]
    stats["accepted"] = len(results)
    return results, stats
```

Sort by the `datetime` instant, not the ISO string: fractional seconds have variable precision and may sort incorrectly as text. The sample is synthetic; it generates no network activity and attributes no intent.
