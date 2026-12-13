# Purple Team validation track

This track contains 30 numbered labs. Difficulty does not necessarily increase with each number. Every lab has a guide and a spoiler solution in `surrender/SOLUTION.md`.
`D1–D4` estimates complexity; `T0–T3` estimates demonstrated depth. These are not official NICE, SFIA, CREST, or OSCP equivalences. The first 20 are mostly guided/documentary analysis (`D1/D2`, `T0/T1`). Every lab also includes an optional, provisional D4/T3 expert gauntlet with a step-by-step solution in `surrender/SOLUTION.md`. Labs 21–24 add a guided integrated task (`D1/T3`), ambiguous analysis without operation (`D4/T1`), verifiable practice (`D3/T2`), and a multi-component capstone (`D4/T3`). Ratings 21–24 remain provisional until runtime testing and rubric pilots. Labs 25–29 add multi-zone DMZ, Kubernetes, cloud identity, and AI; those ratings are also provisional and are not certifications. Red 19, Blue 14, and Purple 12 now share a D1–D4 synthetic behavior simulator; it has no malware or real host/network effects, and its advanced ratings require student piloting.

To select a Docker lab, run from the repository root:

```powershell
.\src\scripts\start-lab.ps1 -Team purple -Number 00
.\src\scripts\stop-lab.ps1
```

Replace `00` with the desired lab number. Labs marked Offline do not start containers.

| # | Lab | Difficulty | Depth | Minutes | Mode |
|---:|---|---|---|---:|---|
| 00 | [Duckling: Red ↔ Blue](00-duckling/GUIDE.md) | D2 | T1 | 25 min | Docker (`purple-00`) |
| 01 | [Web acceptance test](01-web-acceptance-test/GUIDE.md) | D2 | T1 | 30 min | Docker (`purple-01`) |
| 02 | [Hardening validation](02-hardening-validation/GUIDE.md) | D2 | T1 | 35 min | Docker (`purple-02`) |
| 03 | [Event correlation](03-event-correlation/GUIDE.md) | D2 | T1 | 35 min | Docker (`purple-03`) |
| 04 | [Hijacked Day: coordination](04-hijacked-day/GUIDE.md) | D2 | T1 | 60 min | Offline |
| 05 | [Flow validation](05-flow-and-alert-validation/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 06 | [BLE and privacy](06-ble-privacy/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 07 | [Controlled decoding](07-controlled-decoding/GUIDE.md) | D1 | T0 | 15 min | Offline |
| 08 | [Assembly review](08-assembly-review/GUIDE.md) | D1 | T0 | 30 min | Offline |
| 09 | [Data minimization](09-data-minimization/GUIDE.md) | D2 | T1 | 25 min | Offline |
| 10 | [Segmentation review](10-segmentation-review/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 11 | [Identity and alerts](11-identity-and-alerts/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 12 | [Purple containment and recovery validation](12-verifiable-recovery/GUIDE.md) | D4 | T3 | 180 min | Docker (`purple-12`) |
| 13 | [Cloud controls](13-cloud-controls/GUIDE.md) | D2 | T1 | 35 min | Offline |
| 14 | [Web policy](14-web-policy/GUIDE.md) | D1 | T0 | 25 min | Docker (`purple-14`) |
| 15 | [Telemetry coverage](15-telemetry-coverage/GUIDE.md) | D2 | T1 | 35 min | Offline |
| 16 | [Finding prioritization](16-finding-prioritization/GUIDE.md) | D2 | T1 | 35 min | Offline |
| 17 | [Coordinated response](17-coordinated-response/GUIDE.md) | D2 | T1 | 50 min | Offline |
| 18 | [Regression tests](18-regression-testing/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 19 | [Purple capstone: incident day](19-purple-incident-capstone/GUIDE.md) | D2 | T1 | 60 min | Offline |
| 20 | [API record cycle: test, event, fix](20-api-record-cycle/GUIDE.md) | D3 | T2 | 120 min | Docker (`purple-20`) |
| 21 | [Guided Red→Blue→Purple cycle](21-guided-purple-cycle/GUIDE.md) | D1 | T3 | 60 min | Docker (`purple-21`) |
| 22 | [Purple review of ambiguous evidence](22-ambiguous-evidence-review/GUIDE.md) | D4 | T1 | 120 min | Offline |
| 23 | [Multi-point regression](23-multi-point-regression/GUIDE.md) | D3 | T2 | 90 min | Docker (`purple-23`) |
| 24 | [D4/T3 integrated capstone: assessment and retest](24-integrated-capstone/GUIDE.md) | D4 | T3 | 240 min | Docker (`purple-24`) |
| 25 | [Purple: independent DMZ validation](25-purple-dmz-validation/GUIDE.md) | D4 | T3 | 180 min | Docker (`purple-25`) |
| 26 | [Original Fix-the-Flag: Kubernetes hardening](26-kubernetes-fix-the-flag/GUIDE.md) | D3 | T1 | 90 min | Offline |
| 27 | [Purple cloud identity cycle](27-cloud-identity-cycle/GUIDE.md) | D4 | T1 | 90 min | Offline |
| 28 | [Purple validation of AI controls](28-ai-control-validation/GUIDE.md) | D3 | T1 | 75 min | Offline |
| 29 | [Purple capstone: multi-zone range](29-integrated-multi-zone-capstone/GUIDE.md) | D4 | T3 | 240 min | Docker (`purple-29`) |
