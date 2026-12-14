# Red 31 — Solution (spoiler / reference plan)

Only open this after attempting the lab. This is a reference brief, not the only
correct answer.

| Stage | Observable (telemetry) | ATT&CK tactic (example) | Expected detection |
|---|---|---|---|
| Initial access | `wscript.exe` child of `outlook.exe` on WS-07, 2026-10-01T13:12Z | Initial Access / Execution | Office app spawning a scripting host |
| Persistence | scheduled task `\Microsoft\Windows\UpdateSync` created 13:15Z | Persistence | New scheduled task masquerading as a system task |
| Discovery | `net group /domain` on WS-07, 2026-10-05 | Discovery | Built-in domain enumeration off a normal workstation |
| Lateral movement | `virtual_contact` WS-07 → FILE-03, 2026-10-09 | Lateral Movement | Reused credential reaching a new host |
| Collection / staging | 700 MB synthetic archive on FILE-03, 2026-10-14 | Collection | Large archive assembled where none belongs |
| Exfiltration | chunked egress to `203.0.113.200`, 2026-10-18 | Exfiltration / C2 | Anomalous outbound volume to new infrastructure |

**Handoff facts for Blue 33:** initial-access host `WS-07`, time `2026-10-01T13:12:00Z`,
persistence `scheduled_task`, exfil destination `203.0.113.200`, **dwell = 17 days**
(2026-10-01 → 2026-10-18).

**Decoys/noise:** the 2026-10-02 benign patch reboot and the later unrelated logons
are noise — do not include them in the kill chain.

## Evasion appendix (expert)

- Spread exfil over 30 days → control: long-window egress-volume baselining, not a
  single-day threshold.
- Rename the scheduled task to a plausible vendor name → control: task **creation**
  alerting and allow-listing, not name matching.
- DNS-over-HTTPS exfil → control: egress policy forcing DNS through inspected resolvers.

**Lesson:** APT emulation reproduces *behavior under authorization* and specifies the
detection and its pass criterion up front — and survives its own evasion review.
