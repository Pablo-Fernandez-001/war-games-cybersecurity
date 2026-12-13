# Surrender — R20: API authorization matrix

1. Start only `red/20` with `src\scripts\start-lab.ps1 -Team red -Number 20`.
2. Run `python src\labs\api-lab\check_matrix.py`. The owner and anonymous cases should return `200` and `401`; Alice reading Bob's record returns `200` on the intentionally vulnerable target, although the safe expected result is `403`.
3. The script should exit nonzero because it compares results with the secure matrix and detects cross-owner access. Bodies and logs use synthetic subjects/data; tokens are not logged.
4. Purple 20 retests the reference, where the matrix should be `200, 403, 200, 401`. The correct control checks identity and ownership before returning the record.

Do not treat this fixed case as a general API security assessment or point tools at another host.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-20`; read the guide's stated stop condition.
2. **Perform the first task.** Run `python src/labs/api-lab/check_matrix.py` against Red 20.
3. **Analyze the evidence.** Compare owner, cross-owner, and anonymous statuses with the expected matrix.
4. **Reach the lab-specific conclusion.** Record the cross-owner 200 as the single practice finding and verify the hardened reference denies it.
5. **Check the expected result.** The owner may read their record; another user must be denied; missing identity must be rejected. The starter intentionally lacks one control. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-20`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Run `python src\labs\api-lab\check_matrix.py`; classify responses with the access matrix and document synthetic evidence. A nonzero exit is expected when the cross-owner case is detected.
3. **Write the baseline result.** Compare observations to this acceptance statement: The owner may read their record; another user must be denied; missing identity must be rejected. The starter intentionally lacks one control. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
