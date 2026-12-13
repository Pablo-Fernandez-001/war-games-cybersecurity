# Defensive Blue Team track

**Spanish:** [README.es.md](README.es.md)

This track contains 30 numbered labs. Difficulty does not necessarily increase with each number. Every lab has a guide and a spoiler solution in `surrender/SOLUCION.md`.
`D1–D4` estimates complexity; `T0–T3` estimates demonstrated depth. These are not official NICE, SFIA, CREST, or OSCP equivalences. The first 20 are mostly guided/documentary analysis (`D1/D2`, `T0/T1`). Labs 21–24 add a guided integrated task (`D1/T3`), ambiguous analysis without operation (`D4/T1`), verifiable practice (`D3/T2`), and a multi-component capstone (`D4/T3`). Ratings 21–24 remain provisional until runtime testing and rubric pilots. Labs 25–29 add multi-zone DMZ, Kubernetes, cloud identity, and AI; those ratings are also provisional and are not certifications.

To select a Docker lab, run from the repository root:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Team blue -Number 00
.\src\scripts\detener-laboratorio.ps1
```

Replace `00` with the desired lab number. Labs marked Offline do not start containers.

| # | Lab | Difficulty | Depth | Minutes | Mode |
|---:|---|---|---|---:|---|
| 00 | [Duckling: event triage](00-patito/GUIA.md) | D1 | T0 | 15 min | Docker (`blue-00`) |
| 01 | [Web baseline](01-principiante/GUIA.md) | D1 | T0 | 20 min | Docker (`blue-01`) |
| 02 | [Headers and hardening](02-intermedio/GUIA.md) | D1 | T0 | 20 min | Docker (`blue-02`) |
| 03 | [Event quality](03-avanzado/GUIA.md) | D2 | T1 | 25 min | Docker (`blue-03`) |
| 04 | [Hijacked Day: triage](04-hijacked-day/GUIA.md) | D2 | T1 | 40 min | Offline |
| 05 | [Offline network flows](05-flujos-red/GUIA.md) | D2 | T1 | 20 min | Offline |
| 06 | [BLE telemetry](06-ble-offline/GUIA.md) | D2 | T1 | 20 min | Offline |
| 07 | [Detection logic](07-reglas-deteccion/GUIA.md) | D2 | T1 | 30 min | Offline |
| 08 | [Initial incident investigation](08-investigacion-incidente/GUIA.md) | D2 | T1 | 40 min | Offline |
| 09 | [Data minimization](09-proteccion-datos/GUIA.md) | D2 | T1 | 25 min | Offline |
| 10 | [Docker hardening](10-hardening-docker/GUIA.md) | D2 | T1 | 30 min | Offline |
| 11 | [Identity logs](11-identidad-logs/GUIA.md) | D2 | T1 | 20 min | Offline |
| 12 | [Vulnerability management](12-gestion-vulnerabilidades/GUIA.md) | D2 | T1 | 35 min | Offline |
| 13 | [Threats and controls](13-modelado-amenazas/GUIA.md) | D2 | T1 | 30 min | Offline |
| 14 | [Ransomware tabletop](14-ransomware-tabletop/GUIA.md) | D2 | T1 | 45 min | Offline |
| 15 | [Cloud IAM review](15-cloud-iam-review/GUIA.md) | D2 | T1 | 30 min | Offline |
| 16 | [Static code review](16-revision-codigo/GUIA.md) | D1 | T0 | 20 min | Offline |
| 17 | [Alert tuning](17-ajuste-alertas/GUIA.md) | D2 | T1 | 30 min | Offline |
| 18 | [Purple validation](18-validacion-purple/GUIA.md) | D2 | T1 | 40 min | Offline |
| 19 | [Blue capstone: response](19-capstone-blue/GUIA.md) | D2 | T1 | 60 min | Offline |
| 20 | [Noisy telemetry parser](20-parser-eventos/GUIA.md) | D3 | T2 | 150 min | Offline |
| 21 | [Guided incident closure](21-cierre-guiado/GUIA.md) | D1 | T3 | 45 min | Offline |
| 22 | [Ambiguous evidence triage](22-triage-evidencia-ambigua/GUIA.md) | D4 | T1 | 120 min | Offline |
| 23 | [Multi-source correlation](23-correlacion-multifuente/GUIA.md) | D3 | T2 | 180 min | Offline |
| 24 | [Integrated response and retest](24-respuesta-integrada/GUIA.md) | D4 | T3 | 240 min | Offline |
| 25 | [Detection in segmented DMZ](25-deteccion-dmz/GUIA.md) | D4 | T2 | 120 min | Docker (`blue-25`) |
| 26 | [Kubernetes audit hunt](26-hunt-kubernetes/GUIA.md) | D4 | T1 | 90 min | Offline |
| 27 | [Cloud identity hunt](27-hunt-identidad-cloud/GUIA.md) | D4 | T1 | 90 min | Offline |
| 28 | [AI service triage](28-triage-ai/GUIA.md) | D3 | T1 | 75 min | Offline |
| 29 | [Blue capstone: DMZ incident](29-capstone-soc-dmz/GUIA.md) | D4 | T3 | 240 min | Docker (`blue-29`) |
