**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — R20: API authorization matrix

1. Start only `red/20` with `src\scripts\iniciar-laboratorio.ps1 -Team red -Number 20`.
2. Run `python src\laboratorio\api-lab\check_matrix.py`. The owner and anonymous cases should return `200` and `401`; Alice reading Bob's record returns `200` on the intentionally vulnerable target, although the safe expected result is `403`.
3. The script should exit nonzero because it compares results with the secure matrix and detects cross-owner access. Bodies and logs use synthetic subjects/data; tokens are not logged.
4. Purple 20 retests the reference, where the matrix should be `200, 403, 200, 401`. The correct control checks identity and ownership before returning the record.

Do not treat this fixed case as a general API security assessment or point tools at another host.
