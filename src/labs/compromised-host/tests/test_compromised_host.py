import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from host import build_host, public_host  # noqa: E402
from ir import remediate, malicious_ids  # noqa: E402

SCENARIOS = ("ransomware", "trojan", "botnet", "worm")


def run_ir(scenario, flag, payload):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "p.json"
        path.write_text(json.dumps(payload), encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, str(LAB / "ir.py"), scenario, flag, str(path)],
            capture_output=True, text=True,
        )
        return proc.returncode, proc.stdout


class Safety(unittest.TestCase):
    def test_public_hides_truth_and_flags(self):
        for name in SCENARIOS:
            blob = json.dumps(public_host(name))
            self.assertNotIn("_malicious", blob, name)
            self.assertNotIn("_ground_truth", blob, name)
            self.assertNotIn("plaintext", blob, name)

    def test_safety_block_declares_no_real_effects(self):
        for name in SCENARIOS:
            s = build_host(name)["safety"]
            for flag in ("network_access", "host_file_access", "disk_writes", "child_processes"):
                self.assertFalse(s[flag])


class RansomwareRemediation(unittest.TestCase):
    def good_plan(self):
        key = build_host("ransomware")["_ground_truth"]["key_hex"]
        return {"kill_pids": [4821], "remove_persistence": ["run-updatesync"],
                "block_connections": ["c1"], "restore_hosts": True,
                "enable_defenses": ["realtime_protection"], "decrypt_key": key}

    def test_complete_plan_cleans_and_recovers(self):
        self.assertEqual(run_ir("ransomware", "--plan", self.good_plan())[0], 0)

    def test_without_key_files_not_recovered(self):
        plan = self.good_plan()
        del plan["decrypt_key"]
        self.assertEqual(run_ir("ransomware", "--plan", plan)[0], 1)

    def test_killing_legit_process_is_collateral(self):
        plan = self.good_plan()
        plan["kill_pids"].append(512)  # explorer.exe, legitimate
        self.assertEqual(run_ir("ransomware", "--plan", plan)[0], 1)

    def test_incomplete_plan_fails(self):
        plan = self.good_plan()
        plan["remove_persistence"] = []
        self.assertEqual(run_ir("ransomware", "--plan", plan)[0], 1)


class TrojanAssessment(unittest.TestCase):
    def test_correct_footholds_and_decrypted_config_pass(self):
        truth = build_host("trojan")["_ground_truth"]
        answer = {"footholds": sorted(malicious_ids(build_host("trojan"))),
                  "config_plaintext": truth["config_plain"]}
        self.assertEqual(run_ir("trojan", "--assess", answer)[0], 0)

    def test_accusing_legit_service_fails(self):
        truth = build_host("trojan")["_ground_truth"]
        answer = {"footholds": sorted(malicious_ids(build_host("trojan"))) + ["persist:svc-audio"],
                  "config_plaintext": truth["config_plain"]}
        self.assertEqual(run_ir("trojan", "--assess", answer)[0], 1)

    def test_wrong_config_fails(self):
        answer = {"footholds": sorted(malicious_ids(build_host("trojan"))),
                  "config_plaintext": "C2=wrong"}
        self.assertEqual(run_ir("trojan", "--assess", answer)[0], 1)


class BotnetRemediation(unittest.TestCase):
    def good_plan(self):
        return {"kill_pids": [2075], "remove_persistence": ["run-botclient"],
                "block_connections": ["b1", "b2"], "restore_hosts": True,
                "enable_defenses": ["firewall"]}

    def test_complete_plan_passes(self):
        self.assertEqual(run_ir("botnet", "--plan", self.good_plan())[0], 0)

    def test_missing_one_c2_connection_fails(self):
        plan = self.good_plan()
        plan["block_connections"] = ["b1"]
        self.assertEqual(run_ir("botnet", "--plan", plan)[0], 1)

    def test_killing_real_svchost_is_collateral(self):
        plan = self.good_plan()
        plan["kill_pids"].append(410)  # real svchost.exe
        self.assertEqual(run_ir("botnet", "--plan", plan)[0], 1)


if __name__ == "__main__":
    unittest.main()
