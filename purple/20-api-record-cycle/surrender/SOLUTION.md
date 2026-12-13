# Surrender — P20: API test, logging, and remediation cycle

1. Start only `purple/20` with `src\scripts\start-lab.ps1 -Team purple -Number 20`.
2. Run `python src\labs\api-lab\compare_matrix.py`. Practice returns `200, 200, 200, 401`; the hardened reference returns `200, 403, 200, 401`. The intended change denies cross-owner reads while preserving owner access and anonymous rejection.
3. Correlate four cases with `docker compose logs api-practice api-reference`. Events include only synthetic identity, record ID, HTTP decision, and `SYNTHETIC` label; tokens must not be logged.
4. Retest by rerunning the comparator and confirming the full matrix passes. Practice demonstrates one specific flaw; the reference demonstrates the expected control, not general API security.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-20`; read the guide's stated stop condition.
2. **Perform the first task.** Run the fixed API matrix and compare practice with reference.
3. **Analyze the evidence.** Verify owner read remains allowed while cross-owner and anonymous decisions are denied.
4. **Reach the lab-specific conclusion.** Check that logs expose no tokens and hand off reproducible evidence.
5. **Check the expected result.** Owner access works, cross-owner access is denied, logs contain no secrets, and automated retest passes against the corrected reference. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-20`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Run `compare_matrix.py`; correlate results with Compose logs, identify the missing control, and verify the reference preserves owner access while denying cross-owner access.
3. **Write the baseline result.** Compare observations to this acceptance statement: Owner access works, cross-owner access is denied, logs contain no secrets, and automated retest passes against the corrected reference. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
