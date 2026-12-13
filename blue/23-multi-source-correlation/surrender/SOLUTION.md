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

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence`; read the guide's stated stop condition.
2. **Perform the first task.** Complete `blue/23-multi-source-correlation/starter.py` and run its tests.
3. **Analyze the evidence.** Deduplicate per source and correlate only matching run and trace IDs.
4. **Reach the lab-specific conclusion.** Run the shared evidence case and retain malformed, invalid, unmatched, and delayed-event statistics.
5. **Check the expected result.** Tests cover ordering, fractional precision, invalid records, duplicates, unmatched traces, and the sample package. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Complete `starter.py` under `blue/23-multi-source-correlation`; normalize UTC, deduplicate per source, and correlate only matching run and trace IDs.
3. **Write the baseline result.** Compare observations to this acceptance statement: Tests cover ordering, fractional precision, invalid records, duplicates, unmatched traces, and the sample package. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
