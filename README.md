# War Games Cybersecurity

An original, self-contained cybersecurity learning range for practicing from three professional perspectives: **Red Team, Blue Team, and Purple Team**. The repository contains Docker-backed local targets, synthetic evidence, offline analysis exercises, and guided capstones. It teaches authorized assessment, defensive controls, incident analysis, and professional reporting—not how to target third-party systems.

**Language:** English.

> **Scope:** Use only the targets and synthetic artifacts included here. Network services bind to `127.0.0.1`; never direct tools or techniques from this range at an unrelated host, network, account, or device.

## What is included

- **90 original labs:** 30 per team, numbered `00–29`, from guided fundamentals to multi-component capstones.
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
