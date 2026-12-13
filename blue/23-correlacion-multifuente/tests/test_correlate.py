import json
import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import correlate_sources


PROJECT_ROOT = Path(__file__).resolve().parents[3]
EVIDENCE = PROJECT_ROOT / "src" / "laboratorio" / "cert-prep" / "evidence"


def event(event_id, timestamp, run_id="run-a", trace_id="trace-a", status=200):
    return json.dumps(
        {
            "event_id": event_id,
            "timestamp": timestamp,
            "service": "synthetic-service",
            "event": "test_event",
            "status": status,
            "run_id": run_id,
            "trace_id": trace_id,
            "label": "SYNTHETIC",
        }
    )


class EventCorrelationTests(unittest.TestCase):
    def test_normalizes_sorts_and_correlates_only_matching_run_and_trace(self):
        events, stats = correlate_sources(
            {
                "web": [
                    event("web-later", "2026-03-04T10:00:00Z"),
                    event("web-first", "2026-03-04T04:00:00.2-06:00"),
                    event("web-other-run", "2026-03-04T10:00:01Z", run_id="run-b"),
                ],
                "api": [
                    event("api-first", "2026-03-04T10:00:00.1Z"),
                ],
            }
        )
        self.assertEqual(
            [item["event_id"] for item in events],
            ["web-later", "api-first", "web-first", "web-other-run"],
        )
        self.assertEqual(events[2]["timestamp"], "2026-03-04T10:00:00.200000Z")
        self.assertEqual(stats["correlated_groups"], 1)
        self.assertEqual(stats["unmatched_events"], 1)

    def test_counts_duplicate_malformed_and_invalid_records(self):
        invalid = json.dumps(
            {
                "event_id": "bad",
                "timestamp": "not-a-time",
                "service": "synthetic-service",
                "event": "test_event",
                "status": 200,
                "run_id": "run-a",
                "trace_id": "trace-a",
            }
        )
        _events, stats = correlate_sources(
            {
                "web": [
                    event("one", "2026-03-04T10:00:00Z"),
                    event("one", "2026-03-04T10:00:01Z"),
                    "{malformed",
                    invalid,
                ]
            }
        )
        self.assertEqual(stats["duplicates"], 1)
        self.assertEqual(stats["malformed_json"], 1)
        self.assertEqual(stats["invalid_records"], 1)

    def test_shared_case_preserves_provenance_and_reports_uncertainty(self):
        sources = {
            name: (EVIDENCE / filename).read_text(encoding="utf-8").splitlines()
            for name, filename in (
                ("web", "web-events.jsonl"),
                ("api", "api-events.jsonl"),
            )
        }
        events, stats = correlate_sources(sources)
        self.assertEqual(stats["duplicates"], 1)
        self.assertEqual(stats["malformed_json"], 1)
        self.assertEqual(stats["invalid_records"], 1)
        self.assertGreaterEqual(stats["correlated_groups"], 2)
        self.assertGreater(stats["unmatched_events"], 0)
        self.assertTrue(all(item["label"] == "SYNTHETIC" for item in events))
        self.assertTrue(all(item["source_file"] in ("web", "api") for item in events))


if __name__ == "__main__":
    unittest.main()
