# Scope and safety rules

1. **Authorized scope:** only `127.0.0.1:8080–8085` when required by the selected lab, services in that Compose profile, and synthetic repository files. DMZ APIs do not publish host ports and are reachable only through the documented gateway. Never test another person's IP, domain, network, Bluetooth device, or account.
2. Do not use evasion, persistence, spying, credential theft, exfiltration, or malware techniques. This range studies signals, prevention, detection, and response through simulations.
3. `DEMO-*` strings, users, and events are fictional. Do not enter secrets, personal data, or real samples.
4. Do not add privileged containers, host networking, the Docker socket, host-system mounts, or ports exposed on `0.0.0.0`.
5. Network and Bluetooth exercises use synthetic PCAPs, events, or transcripts. Compose does not access physical adapters.
6. Stop the exercise if traffic leaves the documented local target, real data appears, or an unfamiliar service starts. Preserve synthetic evidence, stop Compose, and re-check scope.
7. This range does not authorize assessment of third-party systems. In real work, obtain written permission, scope, a time window, emergency contacts, and stop rules.
8. The project includes no executable ransomware, spyware, data theft/exfiltration, persistence, evasion, or automated lateral movement. These subjects are covered through prevention, benign analysis, detection, response, and tabletop exercises.
9. Each lab under `../red/`, `../blue/`, or `../purple/` has a `surrender/` folder with educational spoilers. Do not copy fictional values into real systems or enter real data into the range.

## Windows Defender and antivirus alerts

Ransomware-themed labs use inert synthetic telemetry. Red 19, Blue 14, and Purple 12 also run a fixed behavior replay against virtual asset IDs; the replay is an ordinary Python program, not ransomware, and only changes in-memory simulator results. There is no executable ransomware, real file encryption, or real network propagation in this repository. Antivirus products may still flag files based on names or content, and this statement does not prove that a particular alert is a false positive. Keep real-time protection enabled, do not add exclusions or restore/run a quarantined item just to continue the lab, and review the exact detection and file path in Protection History. Update Defender and scan the file; if an inert artifact still appears incorrectly classified, follow Microsoft's false-positive submission process without submitting files that contain personal or confidential data.

## Quick verification

```powershell
docker compose config
docker compose ps
```

Confirm that only the ports needed by the selected profile are published, always on loopback (`127.0.0.1`), and that no capabilities or host mounts were added. Services run as non-root, use read-only filesystems, drop Linux capabilities, and disable privilege escalation; the offline analyzer and behavior simulator have no network. The behavior simulator also has no host mounts and exits after printing its in-memory results. The `dmz` and `application` networks are internal; the gateway is the only multi-homed component, and the APIs remain private. Docker isolation reduces exposure but does not replace a dedicated VM when experimenting with risky software. There are no malware samples to execute.
