import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import mission as fb  # noqa: E402


def correct():
    """A fully-correct submission per mission, built from the engines' ground truth."""
    apt = fb.APT
    full = sorted(fb.mr.spread(fb.mr.WORM_EDGES))
    fixes = ["use parameterized queries", "enforce object-level authorization by owner",
             "normalize the path and allowlist", "escape/encode output with CSP"]
    counterfactual = {k: v for k, v in fb.RANSOM_PLAN.items() if k != "decrypt_key"}
    return {
        "00": {"red": {"footholds": sorted(fb.RANSOM_FOOTHOLDS), "seed": fb.RANSOM_SEED},
               "blue": {"plan": fb.RANSOM_PLAN},
               "purple": {"counterfactual": counterfactual,
                          "control_gap": "no offline/immutable backups; realtime protection disabled"}},
        "01": {"red": {"admin_token": fb.ADMIN_TOKEN, "flag": fb.SECRET_FLAG_MARK},
               "blue": {"rules": fb.WEB_RULES}, "purple": {"fixes": fixes}},
        "02": {"red": {"practice_status": 200, "path": "client -> gateway -> internal api"},
               "blue": {"reference_status": 403},
               "purple": {"cross_owner_denied": 403, "owner_preserved": 200, "backend_unpublished": True}},
        "03": {"red": {"patient_zero": fb.WORM_PZ, "decoy": "ADMIN"},
               "blue": {"infected_count": len(full), "contain": fb.WORM_PZ},
               "purple": {"contain": fb.WORM_PZ, "control": "network segmentation"}},
        "04": {"red": {"c2": fb.BEACON_C2, "beacon_period": 60},
               "blue": {"plan": fb.BOTNET_PLAN},
               "purple": {"block_c2": fb.BEACON_C2, "detection": "fixed period, low jitter, constant bytes"}},
        "05": {"red": {k: apt[k] for k in ("initial_access_host", "persistence_mechanism", "exfil_dest", "dwell_days")},
               "blue": {"initial_access_host": apt["initial_access_host"], "dwell_days": apt["dwell_days"],
                        "iocs": [apt["exfil_dest"], "scheduled_task UpdateSync"]},
               "purple": {"detection_validated": True, "control_gap": "no scheduled-task alerting; no egress baseline"}},
        "06": {"red": {"phishing": sorted(fb.PHISH_SET), "family": "ransomware"},
               "blue": {"plan": fb.RANSOM_PLAN, "capabilities": sorted(fb.TRIAGE_CAPS)},
               "purple": {"controls": sorted(fb.CONTROLS)}},
        "07": {"red": {"phishing": ["e2"], "admin_token": fb.ADMIN_TOKEN, "dmz_status": 200, "flag": fb.PUZZLE_FLAG},
               "blue": {"rules": fb.WEB_RULES, "plan": fb.RANSOM_PLAN,
                        "exfil_dest": apt["exfil_dest"], "dwell_days": apt["dwell_days"]},
               "purple": {"fixes": fixes, "dmz_hardened": 403, "controls": sorted(fb.CONTROLS),
                          "lessons": {"red": "chain footholds", "blue": "detect+recover", "purple": "validate"}}},
    }


class FinalBoss(unittest.TestCase):
    def test_all_eight_missions_exist(self):
        self.assertEqual([m["id"] for m in fb.MISSIONS],
                         ["00", "01", "02", "03", "04", "05", "06", "07"])

    def test_every_mission_clears_with_correct_submission(self):
        answers = correct()
        for m in fb.MISSIONS:
            cleared, _, _ = fb.run_mission(m, answers[m["id"]])
            self.assertTrue(cleared, f"mission {m['id']} should clear")

    def test_empty_submission_never_clears(self):
        for m in fb.MISSIONS:
            cleared, _, _ = fb.run_mission(m, {})
            self.assertFalse(cleared, f"mission {m['id']} must not clear empty")

    def test_gates_lock_dependent_phases(self):
        # mission 00: with no red answer, blue and purple must be LOCKED (not merely failed).
        _, order, results = fb.run_mission(fb.MISSION_BY_ID["00"], {})
        self.assertTrue(results["blue"]["locked"])
        self.assertTrue(results["purple"]["locked"])

    def test_parallel_mission_blue_not_locked_without_red(self):
        # mission 03: red and blue are independent, so blue is graded even if red is absent.
        _, _, results = fb.run_mission(fb.MISSION_BY_ID["03"], {"blue": {"infected_count": 8, "contain": "H3"}})
        self.assertFalse(results["blue"]["locked"])
        self.assertTrue(results["blue"]["passed"])
        self.assertTrue(results["purple"]["locked"])  # purple depends on both


if __name__ == "__main__":
    unittest.main()
