# Blue 37 — Solution (spoiler)

Only open this after attempting the lab.

## The complete IOC catalog (`catalog.json`)

```json
{
  "ransomware": ["conn:c1", "defense:realtime_protection", "hosts:backup.example", "persist:run-updatesync", "pid:4821"],
  "trojan": ["conn:t1", "persist:task-updatecheck", "pid:3310"],
  "botnet": ["conn:b1", "conn:b2", "defense:firewall", "hosts:timeserver.example", "persist:run-botclient", "pid:2075"],
  "worm": ["conn:w1", "defense:realtime_protection", "persist:svc-spooler2", "pid:9001"]
}
```

```powershell
python .\src\labs\compromised-host\detect.py --answers catalog.json   # -> PASS
```

## The benign look-alikes you must NOT alert on

- ransomware: `pid:512` (`explorer.exe`).
- trojan: `pid:640` (`chrome.exe`), `persist:svc-audio` (legit Realtek service).
- botnet: `pid:410` (the real `svchost.exe`).
- Disabled defenses ARE indicators: ransomware/worm have `realtime_protection` off; the
  botnet has `firewall` off — each belongs in the catalog.

**Lesson:** detection coverage and precision are one problem. A catalog that misses the
botnet's second C2 channel (`conn:b2`) fails to contain it; one that alerts on `svchost`
(`pid:410`) drowns the SOC. Both are failures — `detect.py` grades for exactly this.
