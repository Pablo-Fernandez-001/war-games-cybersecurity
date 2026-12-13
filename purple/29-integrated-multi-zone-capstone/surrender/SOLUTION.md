# Surrender — P29: Purple multi-zone capstone

The full matrix verifies health and owner `200` on both sides, with cross-owner and anonymous `200` only in practice and `403` in reference. The gateway connects to DMZ and application; each API connects only to application, with no published ports, and both networks are internal. The ticket links trace evidence, detection, remediation, independent retest, residual risk, and Docker profile shutdown.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-29`; read the guide's stated stop condition.
2. **Perform the first task.** Start Purple 29, run the full matrix, and correlate only matching trace IDs.
3. **Analyze the evidence.** Check network zones, service exposure, detection, and remediation evidence.
4. **Reach the lab-specific conclusion.** Require an independent positive/negative retest and close with residual-risk ownership.
5. **Check the expected result.** Show distinct internal DMZ/app networks, loopback-only ports, unpublished backend, denied cross-owner access, and preserved owner reads. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-29`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `purple-29`; run the fixed full matrix, correlate traces with logs, hand a ticket to Blue, and verify the corrected control against acceptance criteria.
3. **Write the baseline result.** Compare observations to this acceptance statement: Show distinct internal DMZ/app networks, loopback-only ports, unpublished backend, denied cross-owner access, and preserved owner reads. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
