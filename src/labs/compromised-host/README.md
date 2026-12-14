# compromised-host — an already-breached system to repair

A synthetic snapshot of a machine that was **already compromised**, for incident
response and recovery practice. You investigate it and bring it back to a clean,
trustworthy state — per each team's role. Includes **decryption**: the ransomware
scenario locks synthetic files you must recover.

| Scenario | What's wrong | Decryption |
|---|---|---|
| `ransomware` | malicious process + persistence + C2 + tampered hosts + **disabled AV** + encrypted files | recover key from an IOC, decrypt the files |
| `trojan` | RAT process, scheduled-task persistence, C2, an **encrypted config** | deobfuscate the config to reveal the C2 |
| `botnet` | bot client, IRC-like C2 (two connections), persistence, **firewall opened** | — |
| `worm` | spreader process + service persistence + SMB fan-out | — |

**Not malware.** `host.py` prints a *data model* of an infected host; `ir.py` only
mutates that model in memory. Its `safety` block asserts no network, no host file
access, no disk writes, no child processes.

```powershell
# See the infected machine (per team's assigned scenario):
.\src\scripts\start-lab.ps1 -Team blue -Number 34        # ransomware snapshot
python src\labs\compromised-host\host.py --scenario ransomware --show

# Blue/Purple — remediate and recover (grade a plan.json):
python src\labs\compromised-host\ir.py ransomware --plan plan.json

# Red — compromise assessment (enumerate footholds + decrypt config):
python src\labs\compromised-host\ir.py trojan --assess answers.json
```

`plan.json`: `kill_pids`, `remove_persistence`, `block_connections`, `restore_hosts`,
`enable_defenses`, `decrypt_key`. A correct plan removes **every** malicious artifact,
re-enables defenses, recovers the files, and touches **nothing legitimate** (killing a
real process fails the grade). Self-check:
`python -m unittest discover -s src\labs\compromised-host\tests`.
