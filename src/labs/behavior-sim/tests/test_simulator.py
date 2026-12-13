import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from simulator import ASSETS, simulate


class SimulationTests(unittest.TestCase):
    def test_stages_are_cumulative_and_fully_synthetic(self):
        counts = [
            len(simulate("blue", stage)["events"])
            for stage in ("D1", "D2", "D3", "D4")
        ]
        self.assertEqual(counts, sorted(counts))
        report = simulate("blue", "D4")
        self.assertTrue(all(event["label"] == "SYNTHETIC" for event in report["events"]))
        self.assertFalse(any("E012" == event["event_id"] for event in report["events"]))

    def test_virtual_isolation_blocks_only_events_touching_selected_assets(self):
        baseline = simulate("blue", "D4")
        isolated = simulate("blue", "D4", isolated_assets=("WS-01",))
        self.assertGreater(isolated["summary"]["blocked_actions"], 0)
        self.assertLess(isolated["summary"]["virtual_impacts"], baseline["summary"]["virtual_impacts"])
        self.assertEqual(isolated["summary"]["assets_not_isolated"], ["APP-01", "BACKUP-01", "FILE-01"])

    def test_backup_protection_blocks_virtual_backup_impact(self):
        report = simulate("purple", "D4", protect_backup=True)
        backup_impacts = [
            event for event in report["events"]
            if event["kind"] == "virtual_file_impact" and event["asset"] == "BACKUP-01"
        ]
        self.assertEqual(len(backup_impacts), 1)
        self.assertEqual(
            backup_impacts[0]["virtual_decision"],
            "blocked_by_simulated_control",
        )

    def test_unknown_virtual_asset_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown virtual asset"):
            simulate("red", "D1", isolated_assets=("HOST-OUTSIDE-SCOPE",))

    def test_simulation_declares_no_real_world_side_effects(self):
        report = simulate("red", "D4")
        self.assertEqual(set(report["safety"].values()), {True, False})
        self.assertEqual(set(report["summary"]["assets_not_isolated"]), set(ASSETS))


if __name__ == "__main__":
    unittest.main()
