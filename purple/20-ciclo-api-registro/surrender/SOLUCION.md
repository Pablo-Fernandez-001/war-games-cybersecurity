**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — P20: API test, logging, and remediation cycle

1. Start only `purple/20` with `src\scripts\iniciar-laboratorio.ps1 -Team purple -Number 20`.
2. Run `python src\laboratorio\api-lab\compare_matrix.py`. Practice returns `200, 200, 200, 401`; the hardened reference returns `200, 403, 200, 401`. The intended change denies cross-owner reads while preserving owner access and anonymous rejection.
3. Correlate four cases with `docker compose logs api-practice api-reference`. Events include only synthetic identity, record ID, HTTP decision, and `SYNTHETIC` label; tokens must not be logged.
4. Retest by rerunning the comparator and confirming the full matrix passes. Practice demonstrates one specific flaw; the reference demonstrates the expected control, not general API security.
