# War Games Cybersecurity

An original, self-contained cybersecurity learning range for practicing from three professional perspectives: **Red Team, Blue Team, and Purple Team**. The repository contains Docker-backed local targets, synthetic evidence, offline analysis exercises, and guided capstones. It teaches authorized assessment, defensive controls, incident analysis, and professional reporting—not how to target third-party systems.

**Language:** English.

> **Scope:** Use only the targets and synthetic artifacts included here. Network services bind to `127.0.0.1`; never direct tools or techniques from this range at an unrelated host, network, account, or device. For education only — see [`DISCLAIMER.md`](DISCLAIMER.md) (no warranty; authorized, synthetic targets only; the law applies to you).

## What is included

- **90 original labs:** 30 per team, numbered `00–29`, from guided fundamentals to multi-component capstones.
- **21 advanced extension labs** (`30+`): malware-behavior campaign, web exploit-and-patch, incident-response & recovery, SOC detection & IOC cataloguing, social-engineering defense, malware triage, a Cicada-style puzzle, and DMZ build-and-breach — see [Extension labs](#extension-labs-advanced).
- **The Final Boss** (`final-boss/`): 8 escalating, D4/T3, military-grade missions where you run **all three teams at once** in gated phases — see [Final boss](#final-boss).
- A guided **[curriculum](src/CURRICULUM.md)** (zero → red/blue/purple, mapped to OSCP/OSEP/OSWE/GXPN/GCFA/GCIH/CCRTS and more) and a **[disclaimer](DISCLAIMER.md)**.
- **A guide, metadata, and spoiler solution for every lab:** `GUIDE.md`, `lab.json`, and `surrender/SOLUTION.md`; every guide includes an optional provisional D4/T3 expert gauntlet with a step-by-step walkthrough.
- **One-lab-at-a-time launcher:** it shows each lab's difficulty, demonstrated depth, prerequisites, and certification focus before starting its Compose profile.
- **Docker and offline exercises:** a D1–D4 synthetic behavior simulator supports Red/Blue/Purple containment and recovery practice; it has no malware or real host/network effects. Analysis/tabletop labs need no containers; local web/API and segmented-network labs run in isolated Compose profiles.
- **A multi-zone DMZ range:** loopback-only gateways, private APIs, separate internal Docker networks, and one fixed synthetic authorization flaw with a hardened reference.
- **Certification-oriented practice:** labs map to relevant professional objectives without claiming issuer equivalence or guaranteed exam preparation.
- **Synthetic-only evidence:** identities, records, policies, events, and scenarios are fictional.

## Tracks

| Track | Focus | Advanced examples |
|---|---|---|
| `red/` | Written scope, safe local assessment, evidence, and reporting. | Fixed authorization matrix, segmented DMZ review, benign static analysis, and assessment handoff. |
| `blue/` | Triage, event correlation, detection, incident response, and synthetic forensic analysis. | Gateway/API log correlation, Kubernetes audit review, cloud identity changes, and AI-service triage. |
| `purple/` | Validate that tests are observable, controls fix findings, and independent retests close the loop. | DMZ control validation, Kubernetes hardening, identity workflows, and integrated capstones. |

Use the indexes at [`red/README.md`](red/README.md), [`blue/README.md`](blue/README.md), and [`purple/README.md`](purple/README.md). Before choosing a lab, review its guide and `lab.json`. For example:

```text
red/25-multi-zone-dmz-assessment/GUIDE.md
red/25-multi-zone-dmz-assessment/lab.json
red/25-multi-zone-dmz-assessment/surrender/SOLUTION.md  # spoiler
```

### Difficulty and depth

**D1–D4** describe task complexity; **T0–T3** describe the depth of work the lab demonstrates. Every lab also includes an optional D4/T3 expert gauntlet; that extension is provisional and requires student piloting. These are local rubrics, not official levels or conversions to NICE, SFIA, CREST, OffSec, or GIAC. See [`src/RUBRIC.md`](src/RUBRIC.md).

## Extension labs (advanced)

Eight D4/T3 labs form one **malware-behavior campaign**, sharing the synthetic
[`src/labs/malware-range/`](src/labs/malware-range/README.md) simulator. They sit
outside the generated `00–29` catalog (the generator does not manage them) but the
launcher runs them like any other lab. See the [curriculum](src/CURRICULUM.md) for the
full path and cert mapping.

| Lab | Scenario | You must |
|---|---|---|
| [`red/30`](red/30-adversary-emulation-plan/GUIDE.md) | plan the campaign | scope the emulation, map ATT&CK, define the detections Blue/Purple must pass |
| [`blue/30`](blue/30-ransomware-recovery/GUIDE.md) | ransomware | find patient zero, scope impact, derive the key from telemetry and **recover** the synthetic files |
| [`blue/31`](blue/31-worm-containment/GUIDE.md) | worm | find patient zero (not the benign fan-out decoy) and **prove** containment halts spread |
| [`purple/30`](purple/30-beacon-detection-validation/GUIDE.md) | C2 beacon | build a detection with full recall and **no false positive** on a periodic near-miss |
| [`blue/32`](blue/32-ddos-defense/GUIDE.md) | DDoS | tell volumetric + slowloris attacks from a benign flash crowd and block **only** the attack |
| [`purple/31`](purple/31-ddos-mitigation-validation/GUIDE.md) | DDoS validation | independently prove the mitigation has full attacker recall and zero legitimate collateral |
| [`red/31`](red/31-apt-emulation-plan/GUIDE.md) | plan the APT | map a long-dwell intrusion to ATT&CK and set Blue's pass criteria |
| [`blue/33`](blue/33-apt-hunt-capstone/GUIDE.md) | APT hunt | reconstruct the full kill chain across EDR/auth/netflow/DNS and measure dwell time |

A second, hands-on offensive track uses the [`src/labs/vuln-web/`](src/labs/vuln-web/README.md)
target (real SQLi, IDOR, path traversal, reflected injection — synthetic, loopback-only):

| Lab | You must |
|---|---|
| [`red/32`](red/32-web-exploitation/GUIDE.md) | manually exploit all four classes, prove impact, and scope the damage |
| [`purple/32`](purple/32-web-remediation/GUIDE.md) | patch each class correctly and prove every exploit fails with no feature regression |

**Incident response & recovery** — repair an already-compromised synthetic host
([`src/labs/compromised-host/`](src/labs/compromised-host/README.md)), including decryption:

| Lab | You must |
|---|---|
| [`blue/34`](blue/34-ransomware-eradication-recovery/GUIDE.md) | eradicate a ransomware foothold, re-enable defenses, and **decrypt** the locked files |
| [`red/33`](red/33-compromise-assessment/GUIDE.md) | enumerate every foothold on a trojaned host and **decrypt** its C2 config |
| [`purple/33`](purple/33-eradication-validation/GUIDE.md) | validate a botnet eradication is complete with no collateral damage |

**SOC detection, social engineering, triage, puzzle, DMZ** — offline analysis plus a reusable DMZ breach:

| Lab | You must |
|---|---|
| [`blue/35`](blue/35-web-attack-detection/GUIDE.md) | write SIEM rules that catch the Red 32 attacks in logs with no false positives |
| [`blue/37`](blue/37-ioc-detection/GUIDE.md) | build one IOC catalog that detects every compromised host with zero false positives |
| [`blue/36`](blue/36-phishing-analysis/GUIDE.md) | triage synthetic phishing emails and extract the social-engineering indicators |
| [`purple/34`](purple/34-phishing-controls/GUIDE.md) | design the layered control program that stops those lures |
| [`red/34`](red/34-malware-triage/GUIDE.md) | classify a sample's family and capabilities from its behavior report |
| [`red/35`](red/35-cicada-puzzle/GUIDE.md) | peel a three-layer puzzle (base64 → ROT13 → XOR) to recover the flag |
| [`red/36`](red/36-dmz-breach/GUIDE.md) | breach a segmented DMZ through its gateway and scope the blast radius |
| [`purple/35`](purple/35-dmz-hardening/GUIDE.md) | prove the hardened DMZ denies cross-owner access while preserving the owner's |

```powershell
.\src\scripts\start-lab.ps1 -Team blue -Number 30     # detonate in an isolated container
python .\src\labs\malware-range\verify.py ransomware --answers answers.json --key <hex>
```

**Not malware.** The simulator models behavior only. Its own `safety` block asserts
no network, no host file access, no disk writes, no child processes; the sole cipher
operation is a reversible XOR over synthetic strings it generates itself, with no
file-targeting ability. Detonating a scenario only prints JSON. Self-check:
`python -m unittest discover -s src\labs\malware-range\tests`.

## Final boss

The team folders (`red/`, `blue/`, `purple/`) are where you specialize. **The Final Boss is
the confirmation of all three at once.** It is eight escalating missions (`00`–`07`), every
one rated **D4/T3** — the hardest tier — in the spirit of the Spartan maxim that *training
must be harder than the war*. Clear these and the certifications should feel like a rest.

Each mission is worked as **RED → BLUE → PURPLE** in **phases**, and the phases are **gated**:
a phase is not scored until the phases it depends on pass — RED breaches/assesses, BLUE
detects/eradicates/recovers (decryption included), PURPLE validates and documents. (Mission
`03` deliberately runs RED and BLUE in parallel, with PURPLE gated on both, to show
independent vs. dependent phases.) A single runner enforces the gates, grades every phase
against the range's own engines (so results are deterministic and offline), and prints a
**checklist** of what is required and what you got right.

```powershell
python .\src\labs\final-boss\mission.py --list                 # the eight missions
python .\src\labs\final-boss\mission.py 05 --brief             # brief + checklist skeleton
python .\src\labs\final-boss\mission.py 05 --submit answers.json
```

| # | Mission | The gauntlet |
|---|---|---|
| 00 | First Blood | recover one ransomware-locked host end to end (assess → eradicate+decrypt → validate) |
| 01 | Glass Cannon | exploit the web app, detect it, and specify the fix |
| 02 | Siege | breach the DMZ, correlate the fix, validate segmentation + authorization |
| 03 | Wildfire | worm outbreak worked RED/BLUE in parallel, PURPLE proves containment |
| 04 | Hive | map a botnet's C2, eradicate it, validate detection beats the NTP near-miss |
| 05 | Hijacked Day | long-dwell APT: emulate, reconstruct the kill chain, validate detection |
| 06 | Trojan Horse | phishing → ransomware chain: triage, recover, and build the control program |
| 07 | **Mordor** | everything at once — phishing → web → DMZ → ransomware → exfil, strict gates |

Each mission has its own `GUIDE.md` (with the Kali toolchain for producing each answer) and a
`surrender/SOLUTION.md`. Self-check: `python -m unittest discover -s src\labs\final-boss\tests`.

> The Final Boss forces balance: you cannot clear a mission by only attacking or only
> defending. It is deliberately harder than the per-team labs — and, like everything here,
> entirely synthetic and loopback-only.

## Requirements

- Windows and PowerShell (commands below use PowerShell syntax).
- Docker Desktop with the **Linux** container engine and Docker Compose v2 for containerized labs.
- Python 3 for local tests, fixed-target verifiers, and regenerating the catalog.

The new DMZ services use only Python's standard library. The first image build may download the official `python:3.12-slim` base image.

## Quick start

Clone the repository and enter its folder:

```powershell
git clone https://github.com/Pablo-Fernandez-001/war-games-cybersecurity.git
Set-Location .\war-games-cybersecurity
```

Start **one lab at a time**. Choose a track and a two-digit lab number from `00` through `29`:

```powershell
.\src\scripts\start-lab.ps1 -Team red -Number 25
.\src\scripts\start-lab.ps1 -Team blue -Number 25
.\src\scripts\start-lab.ps1 -Team purple -Number 25
```

The launcher prints the lab's D/T ratings and certification focus, stops previous services for this Compose project, and starts only the selected profile. Offline/tabletop labs display their guide and do not start containers. Stop a lab with:

```powershell
.\src\scripts\stop-lab.ps1
```

Do not start every profile together. `red/25` starts only its two practice containers; Blue/Purple 25 and the 29 capstones compare practice and reference. Each DMZ container is limited to 96 MiB of memory and 0.25 CPU.

### DMZ example

Red 25 starts the practice gateway at `http://127.0.0.1:8084`. Run only the supplied fixed matrix:

```powershell
python .\src\labs\dmz-range\verify_matrix.py --mode practice
```

Blue/Purple 25 and all 29 capstones also start the hardened reference at `http://127.0.0.1:8085`:

```powershell
python .\src\labs\dmz-range\verify_matrix.py --mode full
docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference
```

The verifier accepts no host or port arguments; it contacts only the fixed loopback targets. The practice API intentionally allows a synthetic cross-owner read; the reference returns `403`. Neither API is published directly to the host. See [`src/labs/dmz-range/README.md`](src/labs/dmz-range/README.md) for the topology and controls.

## Repository layout

```text
red/                         30 Red Team labs
blue/                        30 Blue Team labs
purple/                      30 Purple Team labs
src/
  scripts/                   one-lab launcher and catalog generator
  labs/
    web-demo/                training web app and hardened reference
    api-lab/                 synthetic authorization case
    dmz-range/               loopback gateways and private APIs
    behavior-sim/            networkless in-memory behavior replay
    cert-prep/               synthetic multi-source evidence
    blue/                    sample events and defensive analyzer
    synthetic/               offline network, BLE, assembly, and incident samples
  CERTIFICATIONS.md         certification paths, sources, and coverage limits
  RUBRIC.md                  local D/T rubric
  SAFETY.md                  scope and safety rules
compose.yaml                 services, internal networks, and per-lab profiles
README.md                    this guide (English)
```

Services are published only on `127.0.0.1:8080–8085`; behavior simulators publish no ports. The Docker networks `dmz` and `application` are internal; the DMZ APIs are reachable only through their documented gateways. Containers run as non-root, use read-only filesystems, drop Linux capabilities, and block privilege escalation; the offline analyzer and behavior simulator have no network. They do not run privileged, mount the Docker socket, or mount personal host folders. Docker reduces exposure but is not a substitute for a dedicated VM/host when handling risky software.

## Certifications and events

Suggested references include **CREST CCRTS** and **OffSec OSEP/PEN-300** for Red; **GIAC GSE**, GCFA, and GCIA for broad Blue/DFIR goals; and **MITRE ATT&CK Defender Purple Teaming Methodology** for Purple. Black Hat provides training completion certificates and offers additional certification exams only for selected courses; there is no single universal “Black Hat” certification. Labs 25–29 use original exercises inspired by public CTF, workshop, and hardening formats; they do not reproduce exams, flags, or course material.

These are learning references, not official equivalences or promises of passing. See [`src/CERTIFICATIONS.md`](src/CERTIFICATIONS.md) for issuer sources and coverage gaps.

## Safety boundaries

- Practice only against the included local services and artifacts. Do not aim tools at another host, domain, network, account, or device.
- This project contains no executable ransomware, spyware, credential/data theft or exfiltration, persistence, evasion, or automated lateral movement.
- The behavior simulator runs in a networkless, read-only, non-root container with no host mounts. It models only fictional events and virtual controls; it never encrypts files or propagates on a real network. Defender may still flag ransomware-themed files, so do not disable protection, add exclusions, or restore/run quarantined items. Review alerts and see [`src/SAFETY.md`](src/SAFETY.md).
- BLE, DNS, networks, cloud identity, Kubernetes, AI, reverse engineering, and incident response use synthetic data, static analysis, or tabletop exercises.
- Stop if traffic leaves the documented local target, real data appears, or an unfamiliar service starts.

Read [`src/SAFETY.md`](src/SAFETY.md) before practicing. Container isolation does not grant authorization to test external systems.

## Development and checks

From the repository root:

```powershell
python .\src\scripts\generate_labs.py --refresh
docker compose config --quiet
python -m unittest discover -s .\src\labs\dmz-range\tests -v
python .\src\labs\web-demo\test_app.py
python -m unittest discover -s .\src\labs\api-lab\tests -v
```

Some student starters are intentionally incomplete; their acceptance tests pass after the challenge is solved. See [`src/CONTRIBUTING.md`](src/CONTRIBUTING.md) for contribution guidelines.

**License:** no `LICENSE` file has been added yet. Until the project chooses a license, public availability on GitHub does not grant additional reuse permissions.
