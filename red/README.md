# Authorized Red Team track

This track contains 30 numbered labs. Difficulty does not necessarily increase with each number. Every lab has a guide and a spoiler solution in `surrender/SOLUTION.md`.
`D1–D4` estimates complexity; `T0–T3` estimates demonstrated depth. These are not official NICE, SFIA, CREST, or OSCP equivalences. The first 20 are mostly guided/documentary analysis (`D1/D2`, `T0/T1`). Every lab also includes an optional, provisional D4/T3 expert gauntlet with a step-by-step solution in `surrender/SOLUTION.md`. Labs 21–24 add a guided integrated task (`D1/T3`), ambiguous analysis without operation (`D4/T1`), verifiable practice (`D3/T2`), and a multi-component capstone (`D4/T3`). Ratings 21–24 remain provisional until runtime testing and rubric pilots. Labs 25–29 add multi-zone DMZ, Kubernetes, cloud identity, and AI; those ratings are also provisional and are not certifications. Red 19, Blue 14, and Purple 12 now share a D1–D4 synthetic behavior simulator; it has no malware or real host/network effects, and its advanced ratings require student piloting.

To select a Docker lab, run from the repository root:

```powershell
.\src\scripts\start-lab.ps1 -Team red -Number 00
.\src\scripts\stop-lab.ps1
```

Replace `00` with the desired lab number. Labs marked Offline do not start containers.

| # | Lab | Difficulty | Depth | Minutes | Mode |
|---:|---|---|---|---:|---|
| 00 | [Scope and observation](00-duckling/GUIDE.md) | D1 | T0 | 15 min | Docker (`red-00`) |
| 01 | [HTTP without guessing](01-known-http-routes/GUIDE.md) | D1 | T0 | 15 min | Docker (`red-01`) |
| 02 | [Demo configuration](02-demo-configuration/GUIDE.md) | D1 | T0 | 20 min | Docker (`red-02`) |
| 03 | [Offline flow analysis](03-offline-flow-analysis/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 04 | [Hijacked Day: reporting](04-hijacked-day/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 05 | [HTTP header inventory](05-http-header-inventory/GUIDE.md) | D1 | T0 | 20 min | Docker (`red-05`) |
| 06 | [Threat modeling](06-threat-modeling/GUIDE.md) | D2 | T1 | 25 min | Offline |
| 07 | [Identity review](07-identity-review/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 08 | [Input validation review](08-input-validation-review/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 09 | [Documented API contract](09-api-contracts/GUIDE.md) | D2 | T1 | 25 min | Offline |
| 10 | [Network segmentation design](10-network-segmentation/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 11 | [DNS log forensics](11-dns-log-forensics/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 12 | [Synthetic BLE records](12-synthetic-ble/GUIDE.md) | D2 | T1 | 20 min | Offline |
| 13 | [Encoding is not encryption](13-encoding-not-encryption/GUIDE.md) | D1 | T0 | 15 min | Offline |
| 14 | [Static assembly analysis](14-static-assembly-analysis/GUIDE.md) | D1 | T0 | 30 min | Offline |
| 15 | [Cloud IAM tabletop](15-cloud-iam-tabletop/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 16 | [Container configuration review](16-container-configuration/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 17 | [Synthetic secret handling](17-synthetic-secret-handling/GUIDE.md) | D1 | T0 | 25 min | Offline |
| 18 | [Professional report](18-professional-report/GUIDE.md) | D2 | T1 | 30 min | Offline |
| 19 | [Red behavior simulation: scope and controls](19-red-capstone/GUIDE.md) | D4 | T3 | 180 min | Docker (`red-19`) |
| 20 | [Local API authorization matrix](20-local-api-authorization-matrix/GUIDE.md) | D2 | T2 | 90 min | Docker (`red-20`) |
| 21 | [Guided finding handoff](21-guided-finding-handoff/GUIDE.md) | D1 | T3 | 45 min | Docker (`red-21`) |
| 22 | [Contradictory evidence package](22-contradictory-evidence/GUIDE.md) | D4 | T1 | 120 min | Offline |
| 23 | [Local multi-point verification](23-local-multi-point-verification/GUIDE.md) | D3 | T2 | 90 min | Docker (`red-23`) |
| 24 | [Integrated assessment and handoff](24-integrated-assessment/GUIDE.md) | D4 | T3 | 240 min | Docker (`red-24`) |
| 25 | [Multi-zone DMZ assessment](25-multi-zone-dmz-assessment/GUIDE.md) | D4 | T2 | 120 min | Docker (`red-25`) |
| 26 | [Original CTF: benign static analysis](26-original-static-analysis/GUIDE.md) | D3 | T1 | 75 min | Offline |
| 27 | [Kubernetes posture review](27-kubernetes-posture/GUIDE.md) | D4 | T1 | 90 min | Offline |
| 28 | [Cloud identity assessment](28-cloud-identity-assessment/GUIDE.md) | D3 | T1 | 90 min | Offline |
| 29 | [Red capstone: DMZ, evidence, and retest](29-dmz-capstone/GUIDE.md) | D4 | T3 | 240 min | Docker (`red-29`) |
