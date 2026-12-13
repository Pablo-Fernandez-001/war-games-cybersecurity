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

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `data/events.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Complete `blue/20-noisy-telemetry-parser/starter.py` and run its unit tests.
3. **Analyze the evidence.** Normalize timestamps, validate schema, preserve first unique event IDs, and count malformed/duplicate rows.
4. **Reach the lab-specific conclusion.** Compare output with `data/events.jsonl` and explain discarded records rather than silently dropping them.
5. **Check the expected result.** Produce a sorted timeline, preserve IDs, count duplicates and invalid records, and pass positive/negative tests. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `data/events.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Complete `starter.py` under `blue/20-noisy-telemetry-parser` and run its unit tests; preserve discard traceability, compare controls, and justify results.
3. **Write the baseline result.** Compare observations to this acceptance statement: Produce a sorted timeline, preserve IDs, count duplicates and invalid records, and pass positive/negative tests. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
