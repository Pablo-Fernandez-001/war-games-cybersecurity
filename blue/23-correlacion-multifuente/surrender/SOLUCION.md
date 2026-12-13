**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — B23: Multi-source correlation

```python
import json
from collections import defaultdict
from datetime import datetime, timezone


def correlate_sources(sources):
    events = []
    seen = set()
    stats = {
        "read": 0,
        "accepted": 0,
        "duplicates": 0,
        "malformed_json": 0,
        "invalid_records": 0,
        "correlated_groups": 0,
        "unmatched_events": 0,
    }

    required = ("event_id", "timestamp", "service", "event", "run_id", "trace_id", "label")
    for source_file, lines in sources.items():
        for line in lines:
            stats["read"] += 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                stats["malformed_json"] += 1
                continue

            if (
                not isinstance(record, dict)
                or any(not isinstance(record.get(key), str) or not record[key] for key in required)
                or type(record.get("status")) is not int
            ):
                stats["invalid_records"] += 1
                continue

            try:
                parsed = datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
            except ValueError:
                stats["invalid_records"] += 1
                continue
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            normalized = parsed.astimezone(timezone.utc)

            duplicate_key = (source_file, record["event_id"])
            if duplicate_key in seen:
                stats["duplicates"] += 1
                continue
            seen.add(duplicate_key)
            record = dict(record)
            record["source_file"] = source_file
            record["timestamp"] = normalized.isoformat().replace("+00:00", "Z")
            events.append((normalized, record))

    events.sort(key=lambda item: (item[0], item[1]["event_id"]))
    results = [record for _instant, record in events]
    sources_by_trace = defaultdict(set)
    for record in results:
        key = (record["run_id"], record["trace_id"])
        sources_by_trace[key].add(record["source_file"])

    stats["correlated_groups"] = sum(
        1 for source_names in sources_by_trace.values() if len(source_names) > 1
    )
    stats["unmatched_events"] = sum(
        1
        for record in results
        if len(sources_by_trace[(record["run_id"], record["trace_id"])]) == 1
    )
    stats["accepted"] = len(results)
    return results, stats
```

Correlation requires both `run_id` and `trace_id`; sharing only one identifier between practice and reference does not prove that events belong to the same run. Results do not attribute intent or prove activity outside the synthetic package.
