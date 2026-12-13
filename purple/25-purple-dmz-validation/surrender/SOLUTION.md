# Surrender — P25: Purple DMZ validation

The full matrix returns practice/reference: health `200/200`, owner `200/200`, cross-owner `200/403`, anonymous `200/403`. Correlate logs by `trace_id`; Blue should alert on cross-owner 200, and Red must stay within fixed loopback targets. The API fix must require owner identity; positive and negative retests confirm legitimate reads still work.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-25`; read the guide's stated stop condition.
2. **Perform the first task.** Start Purple 25 and run the full DMZ matrix.
3. **Analyze the evidence.** Verify owner success and cross-owner/anonymous denial on the hardened reference.
4. **Reach the lab-specific conclusion.** Confirm backend APIs remain unpublished and repeat the matrix as an independent retest.
5. **Check the expected result.** Correlate Red/Blue evidence; practice exposes the fictional record and reference denies it; ticket includes reproducible retest and residual risk. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-25`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `purple-25`; run the full matrix, capture synthetic logs, define detection criteria, and verify owner/cross-owner behavior on the reference.
3. **Write the baseline result.** Compare observations to this acceptance statement: Correlate Red/Blue evidence; practice exposes the fictional record and reference denies it; ticket includes reproducible retest and residual risk. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
