# Blue 37 — IOC detection catalog: alert on every compromised host, zero false positives

**Difficulty D3 · Depth T2 · ~120 min · offline (no container)**

Blue 34 eradicated one host. Now do the SOC job: turn the compromised-host snapshots into
a portable **IOC detection catalog** that would fire on *every* incident type — ransomware,
trojan, botnet, worm — while never alerting on the benign artifacts beside them.

> **Scope and safety.** Synthetic host snapshots; nothing executes. Offline. Read the root
> `DISCLAIMER.md`.

## 1. Read each infected host

```powershell
python .\src\labs\compromised-host\host.py --scenario ransomware --show
python .\src\labs\compromised-host\host.py --scenario trojan --show
python .\src\labs\compromised-host\host.py --scenario botnet --show
python .\src\labs\compromised-host\host.py --scenario worm --show
```

For each, decide which processes, persistence entries, connections, hosts-file entries and
disabled defenses are malicious. Beware the benign look-alikes (the real `svchost`/`explorer`
PIDs, the legitimate audio service) — alerting on those is a false positive that buries a SOC.

## 2. Build the catalog

IOC id format: `pid:<n>`, `persist:<id>`, `conn:<id>`, `hosts:<domain>`, `defense:<name>`
(a disabled defense is itself an indicator). `catalog.json`:

```json
{
  "ransomware": ["pid:4821", "persist:run-updatesync", "conn:c1", "hosts:backup.example", "defense:realtime_protection"],
  "trojan":     ["..."],
  "botnet":     ["..."],
  "worm":       ["..."]
}
```

```powershell
python .\src\labs\compromised-host\detect.py --answers catalog.json
```

**Acceptance:** `PASS` — for every scenario, zero missed indicators and zero false positives.

## Expert gauntlet (optional, D4/T3)

Express three of these indicators as portable detections: a Sigma rule for the registry-Run
persistence, a YARA-style string rule for the dropper command line, and a netflow rule for
the C2 connection. State the one benign artifact in each scenario that a naive rule would
flag, and how your rule excludes it.

## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] All four infected snapshots reviewed
- [ ] Malicious artifacts separated from the benign look-alikes
- [ ] Objective met: catalog detects every IOC with no false positive (`detect.py` prints PASS)
- [ ] Three indicators expressed as portable detections (expert gauntlet) or noted as skipped
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: coverage, the benign look-alikes excluded, and residual risk
