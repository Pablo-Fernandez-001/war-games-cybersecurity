# Synthetic behavior simulation

This range replays a fixed fictional incident against four in-memory asset IDs. D1–D4 add benign noise, delayed telemetry, evidence gaps, and recovery uncertainty. Controls such as isolation and backup protection change only the simulator's virtual decisions.

It does **not** contain malware or implement encryption, file modification, network communication, persistence, evasion, credential access, or process launching. It reads no scenario file, writes no files, and accepts only fixed role/stage/asset choices. The Compose service has no network, ports, bind mounts, writable filesystem, or Linux capabilities; it runs as UID 10001 and exits after printing JSON.

Run a specific stage and virtual controls from the repository root:

```powershell
docker compose --profile blue-14 run --rm behavior-sim-blue --role blue --stage D1
docker compose --profile blue-14 run --rm behavior-sim-blue --role blue --stage D4 --isolate WS-01 --protect-backup
```

Only the selected Compose profile runs. These are defense-training simulations, not a guarantee that Docker is an absolute security boundary; do not add real malware or real host data.
