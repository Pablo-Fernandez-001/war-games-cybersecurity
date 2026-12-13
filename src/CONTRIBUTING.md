# Contributing

Contributions must be original, reproducible, and safe for a local training range. The catalog does not copy machines, flags, text, or solutions from HTB, Black Hat, DEF CON, or other platforms; it references only public formats for progressive learning, hands-on exercises, and role-based paths.

## Proposing a lab

1. Add a numbered directory under `../red/`, `../blue/`, or `../purple/`; for example, `../red/25-new-topic/`.
2. Include `GUIDE.md`, `lab.json`, and `surrender/SOLUTION.md`. Document level, objective, scope, Compose profile (if applicable), steps, evidence, cleanup, and success criteria.
3. Include Red, Blue, and Purple tasks, or explain which teams participate and what artifact they share.
4. Include a reasoned solution in `surrender/`, 100% synthetic data, and remediation/retest guidance.
5. For a new service, bind ports to `127.0.0.1`; use `internal: true` networks; constrain privileges, capabilities, processes, memory, and CPU. Do not mount the host or Docker socket.

## Do not contribute

- Functional malware, ransomware, spyware, credential theft, exfiltration, persistence, evasion, or automated lateral movement.
- Instructions that reach external networks, accounts, radios, devices, or services.
- Personal data, secrets, real samples without clear provenance/licensing, or copied third-party content.
- Privileged containers, host networking, public ports, the Docker socket, or downloads/execution of external payloads.

## Local checks

From the project root, run `python src\scripts\generate_labs.py --refresh`, `docker compose --profile '*' config --quiet`, and the tests under `src\labs\behavior-sim\tests`, `src\labs\web-demo`, `src\labs\api-lab\tests`, `blue\20-noisy-telemetry-parser\tests`, `blue\23-multi-source-correlation\tests`, and `src\labs\dmz-range\tests`. Verify that profiles start only one lab, the behavior simulator has no network or host mounts, gateways publish loopback only, private APIs have no published ports, and relative links and `surrender/` folders exist. Blue parser starters 20 and 23 are intentionally incomplete; their tests should pass after completing each challenge. Avoid unnecessary dependencies.

Before community publication, the project must choose and add a license compatible with all contributions and dependencies; this repository does not yet declare a license.
