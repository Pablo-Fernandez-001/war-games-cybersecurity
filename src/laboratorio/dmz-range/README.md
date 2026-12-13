# Multi-zone range: DMZ, application, and operations

This range models a small architecture with four containers: two HTTP gateways published only on loopback, and two private APIs with no host ports. The DMZ and application zone are separate Docker networks, both `internal: true`; gateways connect to both, while each API connects only to the application network. The operations plane uses `docker compose logs`, not an additional interface on the lab network.

To conserve resources, `red/25` starts only the practice pair (gateway and API); Blue/Purple 25 and capstones 29 compare all four instances. Each container is limited to 96 MiB of memory and 0.25 CPU.

```text
Host 127.0.0.1:8084 ── Practice gateway ── Practice API (private)
Host 127.0.0.1:8085 ── Hardened gateway ── Reference API (private)
                         DMZ                 Application
```

The practice target has one intentional authorization flaw: a synthetic identity different from the owner can read a fictional record. The reference returns `403` for cross-owner or anonymous requests while preserving owner access. There are no credentials, real data, arbitrary paths, command execution, generic exploitation, or Internet egress.

From the repository root, the launcher selects one profile:

```powershell
.\src\scripts\iniciar-laboratorio.ps1 -Team red -Number 25
python .\src\laboratorio\dmz-range\verify_matrix.py --mode practice
```

To compare practice with the reference, select `blue/25`, `purple/25`, or capstone `red|blue|purple/29`, then run:

```powershell
python .\src\laboratorio\dmz-range\verify_matrix.py --mode full
docker compose logs dmz-gateway-practice dmz-api-practice dmz-gateway-reference dmz-api-reference
.\src\scripts\detener-laboratorio.ps1
```

The verifier accepts no host, port, or path arguments; it sends only four known cases to `127.0.0.1:8084` and, in `full` mode, `127.0.0.1:8085`. Trace IDs and all records are synthetic. APIs have no host-published ports; do not change port bindings or add destinations.

## Container controls

Services run unprivileged with `cap_drop: ALL`, `no-new-privileges`, read-only filesystems, and memory, CPU, and process limits. They do not mount host files or the Docker socket. Internal Docker networks do not replace a dedicated VM/host or authorize testing other systems. If Docker is unavailable, the labs still describe scope and evidence, but runtime validation must not be claimed.

## Checks

```powershell
python -m unittest discover -s .\src\laboratorio\dmz-range\tests -v
docker compose config --quiet
```
