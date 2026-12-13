import json
import unittest
from pathlib import Path
import sys


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import parse_events


def event(event_id, timestamp, name="http_request"):
    return json.dumps(
        {
            "event_id": event_id,
            "timestamp": timestamp,
            "event": name,
            "source": "training-web",
            "label": "SYNTHETIC",
        }
    )


class EventParserTests(unittest.TestCase):
    def test_normalizes_timezones_and_sorts_chronologically(self):
        events, stats = parse_events(
            [
                event("exact", "2026-02-01T11:00:00Z"),
                event("fraction", "2026-02-01T11:00:00.2Z"),
                event("later", "2026-02-01T12:00:00Z"),
                event("earlier", "2026-02-01T12:00:01+01:00"),
            ]
        )
        self.assertEqual(
            [item["event_id"] for item in events],
            ["exact", "fraction", "earlier", "later"],
        )
        self.assertEqual(events[1]["timestamp"], "2026-02-01T11:00:00.200000Z")
        self.assertEqual(stats["accepted"], 4)

    def test_counts_and_omits_duplicate_ids(self):
        events, stats = parse_events(
            [
                event("same", "2026-02-01T12:00:00Z"),
                event("same", "2026-02-01T12:00:01Z"),
            ]
        )
        self.assertEqual(len(events), 1)
        self.assertEqual(stats["duplicates"], 1)

    def test_counts_malformed_json_missing_fields_and_invalid_timestamps(self):
        missing_id = json.dumps(
            {
                "timestamp": "2026-02-01T12:00:00Z",
                "event": "http_request",
                "source": "training-web",
            }
        )
        events, stats = parse_events(
            [
                "{bad-json",
                missing_id,
                event("bad-time", "not-a-timestamp"),
                event("valid", "2026-02-01T12:00:00Z"),
            ]
        )
        self.assertEqual([item["event_id"] for item in events], ["valid"])
        self.assertEqual(stats["malformed_json"], 1)
        self.assertEqual(stats["invalid_records"], 2)

    def test_sample_file_preserves_traceability_and_reports_noise(self):
        path = Path(__file__).resolve().parents[1] / "data" / "events.jsonl"
        events, stats = parse_events(path.read_text(encoding="utf-8").splitlines())
        self.assertGreaterEqual(len(events), 10)
        self.assertEqual(stats["duplicates"], 1)
        self.assertEqual(stats["malformed_json"], 1)
        self.assertGreaterEqual(stats["invalid_records"], 2)
        self.assertTrue(all(item["label"] == "SYNTHETIC" for item in events))


if __name__ == "__main__":
    unittest.main()
