"""Synthetic model of an *already-compromised* host, for incident-response practice.

This prints a fixed, synthetic snapshot of a machine that was breached: malicious
processes, persistence, C2 connections, a tampered hosts file, disabled defenses,
and (for ransomware) encrypted synthetic files. Nothing here is real malware and
nothing touches your machine — it is a data model. You remediate it with `ir.py`.

  python host.py --scenario ransomware --show      # print the infected snapshot

Scenarios: ransomware, trojan, botnet, worm. Ground truth (what is malicious, the
decryption key, config plaintext) is under keys starting with `_` and is stripped
from `--show`; `ir.py` imports it to grade your work.
"""

import argparse
import base64
import hashlib
import json

SAFETY = {
    "simulation_only": True,
    "network_access": False,
    "host_file_access": False,
    "disk_writes": False,
    "child_processes": False,
    "note": "A synthetic host snapshot; remediation only mutates this in-memory model.",
}

RANSOM_SEED = "3f91a2c7d05e4b16"
TROJAN_SEED = "9a2fbe4417c0d35e"
RANSOM_DOCS = {
    "Q4-figures.xlsx": "QUARTERLY REPORT (SYNTHETIC) revenue 1000 units; not real data.",
    "contract.docx": "SYNTHETIC CONTRACT between Example A and Example B. Fictional.",
    "clients.csv": "id,name\n1,synthetic-client\n2,synthetic-client",
}
TROJAN_CONFIG = "C2=198.51.100.77:8443; campaign=SYNTHETIC-APT; drop=/ProgramData/cfg.bin"


def derive_key(seed_hex):
    return hashlib.sha256(bytes.fromhex(seed_hex)).digest()[:16]


def xor_bytes(data, key):
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def encrypt_config(plaintext, key):
    return base64.b64encode(xor_bytes(plaintext.encode(), key)).decode()


def decrypt_config(blob_b64, key):
    return xor_bytes(base64.b64decode(blob_b64), key).decode("utf-8", "replace")


def build_ransomware():
    key = derive_key(RANSOM_SEED)
    return {
        "scenario": "ransomware", "host": "WS-RANSOM", "label": "SYNTHETIC", "safety": SAFETY,
        "processes": [
            {"pid": 512, "name": "explorer.exe", "_malicious": False},
            {"pid": 4821, "name": "svohost.exe",
             "commandline": "svohost.exe /enc /id 3f91a2c7d05e4b16", "_malicious": True},
        ],
        "persistence": [
            {"id": "run-updatesync", "type": "registry_run",
             "detail": "HKCU\\...\\Run UpdateSync = svohost.exe", "_malicious": True},
        ],
        "connections": [{"id": "c1", "remote": "203.0.113.200:443", "_malicious": True}],
        "hosts_file": [{"domain": "backup.example", "ip": "203.0.113.200", "_malicious": True}],
        "defenses": {"realtime_protection": False, "firewall": True},
        "files": [{"name": n, "cipher_hex": xor_bytes(t.encode(), key).hex()}
                  for n, t in RANSOM_DOCS.items()],
        "_ground_truth": {
            "key_hex": key.hex(), "key_hint": "process 4821 commandline '/id <seed>'",
            "plaintext": RANSOM_DOCS,
        },
    }


def build_trojan():
    key = derive_key(TROJAN_SEED)
    return {
        "scenario": "trojan", "host": "WS-TROJAN", "label": "SYNTHETIC", "safety": SAFETY,
        "processes": [
            {"pid": 640, "name": "chrome.exe", "_malicious": False},
            {"pid": 3310, "name": "rundll32.exe",
             "commandline": "rundll32 cfg.bin,Start /k 9a2fbe4417c0d35e", "_malicious": True},
        ],
        "persistence": [
            {"id": "svc-audio", "type": "service", "detail": "Realtek Audio", "_malicious": False},
            {"id": "task-updatecheck", "type": "scheduled_task",
             "detail": "rundll32 cfg.bin", "_malicious": True},
        ],
        "connections": [{"id": "t1", "remote": "198.51.100.77:8443", "_malicious": True}],
        "hosts_file": [],
        "defenses": {"realtime_protection": True, "firewall": True},
        "encrypted_config": {"blob_b64": encrypt_config(TROJAN_CONFIG, key),
                             "hint": "key = sha256(seed from process 3310 '/k <seed>')[:16]"},
        "files": [],
        "_ground_truth": {"key_hex": key.hex(), "config_plain": TROJAN_CONFIG,
                          "config_marker": "198.51.100.77"},
    }


def build_botnet():
    return {
        "scenario": "botnet", "host": "WS-BOT", "label": "SYNTHETIC", "safety": SAFETY,
        "processes": [
            {"pid": 410, "name": "svchost.exe", "_malicious": False},
            {"pid": 2075, "name": "wscript.exe",
             "commandline": "wscript bot.js", "_malicious": True},
        ],
        "persistence": [
            {"id": "run-botclient", "type": "registry_run",
             "detail": "HKCU\\...\\Run BotClient = wscript bot.js", "_malicious": True},
        ],
        "connections": [
            {"id": "b1", "remote": "203.0.113.9:6667", "_malicious": True},
            {"id": "b2", "remote": "203.0.113.9:6667", "_malicious": True},
        ],
        "hosts_file": [{"domain": "timeserver.example", "ip": "203.0.113.9", "_malicious": True}],
        "defenses": {"realtime_protection": True, "firewall": False},
        "files": [],
        "_ground_truth": {},
    }


def build_worm():
    return {
        "scenario": "worm", "host": "FILE-WORM", "label": "SYNTHETIC", "safety": SAFETY,
        "processes": [{"pid": 9001, "name": "spreader.exe", "_malicious": True}],
        "persistence": [{"id": "svc-spooler2", "type": "service",
                         "detail": "Print Spooler Helper", "_malicious": True}],
        "connections": [{"id": "w1", "remote": "10.1.1.0/24:445", "_malicious": True}],
        "hosts_file": [],
        "defenses": {"realtime_protection": False, "firewall": True},
        "files": [],
        "_ground_truth": {},
    }


BUILDERS = {"ransomware": build_ransomware, "trojan": build_trojan,
            "botnet": build_botnet, "worm": build_worm}


def build_host(name):
    return BUILDERS[name]()


def _strip(obj):
    if isinstance(obj, dict):
        return {k: _strip(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [_strip(x) for x in obj]
    return obj


def public_host(name):
    state = build_host(name)
    state.pop("_ground_truth", None)
    return _strip(state)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--scenario", choices=tuple(BUILDERS), required=True)
    parser.add_argument("--show", action="store_true", help="Print the infected snapshot.")
    args = parser.parse_args()
    print(json.dumps(public_host(args.scenario), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
