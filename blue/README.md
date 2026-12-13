# Defensive Blue Team track

This track contains 30 numbered labs. Difficulty does not necessarily increase with each number. Every lab has a guide and a spoiler solution in `surrender/SOLUTION.md`.
`D1–D4` estimates complexity; `T0–T3` estimates demonstrated depth. These are not official NICE, SFIA, CREST, or OSCP equivalences. The first 20 are mostly guided/documentary analysis (`D1/D2`, `T0/T1`). Every lab also includes an optional, provisional D4/T3 expert gauntlet with a step-by-step solution in `surrender/SOLUTION.md`. Labs 21–24 add a guided integrated task (`D1/T3`), ambiguous analysis without operation (`D4/T1`), verifiable practice (`D3/T2`), and a multi-component capstone (`D4/T3`). Ratings 21–24 remain provisional until runtime testing and rubric pilots. Labs 25–29 add multi-zone DMZ, Kubernetes, cloud identity, and AI; those ratings are also provisional and are not certifications. Red 19, Blue 14, and Purple 12 now share a D1–D4 synthetic behavior simulator; it has no malware or real host/network effects, and its advanced ratings require student piloting.

To select a Docker lab, run from the repository root:

```powershell
.\src\scripts\start-lab.ps1 -Team blue -Number 00
.\src\scripts\stop-lab.ps1
```

Replace `00` with the desired lab number. Labs marked Offline do not start containers.

| # | Lab | Difficulty | Depth | Minutes | Mode |
|---:|---|---|---|---:|---|
| 00 | [Duckling: event triage](00-duckling/GUIDE.md) | D1 | T0 | 15 min | Docker (`blue-00`) |
| 01 | [Web baseline](01-web-baseline/GUIDE.md) | D1 | T0 | 20 min | Docker (`blue-01`) |
| 02 | [Headers and hardening](02-headers-and-hardening/GUIDE.md) | D1 | T0 | 20 min | Docker (`blue-02`) |
| 03 | [Event quality](03-event-quality/GUIDE.md) | D2 | T1 | 25 min | Docker (`blue-03`) |
| 04 | [Hijacked Day: triage](04-hijacked-day/GUIDE.md) | D2 | T1 | 40 min | Offline |
| 05 | [Offline network flows](05-offline-network-flows/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 06 | [BLE telemetry](06-ble-telemetry/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 07 | [Detection logic](07-detection-logic/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 08 | [Initial incident investigation](08-initial-incident-investigation/GUIDE.md) | D2 | T1 | 40 min | Offline |
| 09 | [Data minimization](09-data-minimization/GUIDE.md) | D2 | T1 | 25 min | Offline |
| 10 | [Docker hardening](10-docker-hardening/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 11 | [Identity logs](11-identity-logs/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 12 | [Vulnerability management](12-vulnerability-management/GUIDE.md) | D2 | T1 | 35 min | Offline |
| 13 | [Threats and controls](13-threats-and-controls/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 14 | [Ransomware-like behavior simulation](14-ransomware-tabletop/GUIDE.md) | D4 | T3 | 180 min | Docker (`blue-14`) |
| 15 | [Cloud IAM review](15-cloud-iam-review/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 16 | [Static code review](16-static-code-review/GUIDE.md) | D1 | T0 | 20 min | Offline |
| 17 | [Alert tuning](17-alert-tuning/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 18 | [Purple validation](18-purple-validation/GUIDE.md) | D2 | T1 | 40 min | Offline |
| 19 | [Blue capstone: response](19-blue-response-capstone/GUIDE.md) | D2 | T1 | 60 min | Offline |
| 20 | [Noisy telemetry parser](20-noisy-telemetry-parser/GUIDE.md) | D3 | T2 | 150 min | Offline |
| 21 | [Guided incident closure](21-guided-incident-closure/GUIDE.md) | D1 | T3 | 45 min | Offline |
| 22 | [Ambiguous evidence triage](22-ambiguous-evidence-triage/GUIDE.md) | D4 | T1 | 120 min | Offline |
| 23 | [Multi-source correlation](23-multi-source-correlation/GUIDE.md) | D3 | T2 | 180 min | Offline |
| 24 | [Integrated response and retest](24-integrated-response-retest/GUIDE.md) | D4 | T3 | 240 min | Offline |
| 25 | [Detection in segmented DMZ](25-segmented-dmz-detection/GUIDE.md) | D4 | T2 | 120 min | Docker (`blue-25`) |
| 26 | [Kubernetes audit hunt](26-kubernetes-audit-hunt/GUIDE.md) | D4 | T1 | 90 min | Offline |
| 27 | [Cloud identity hunt](27-cloud-identity-hunt/GUIDE.md) | D4 | T1 | 90 min | Offline |
| 28 | [AI service triage](28-ai-service-triage/GUIDE.md) | D3 | T1 | 75 min | Offline |
| 29 | [Blue capstone: DMZ incident](29-soc-dmz-capstone/GUIDE.md) | D4 | T3 | 240 min | Docker (`blue-29`) |
