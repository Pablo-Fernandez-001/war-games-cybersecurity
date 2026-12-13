# Surrender — 00: Duckling: Red ↔ Blue

**Expected reasoning:** Behavior changes from synthetic-data response 200 to controlled 404.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to correlate a local observation with telemetry and a control.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-00`; read the guide's stated stop condition.
2. **Perform the first task.** Start Purple 00 and compare `/public-config` on practice and hardened local services.
3. **Analyze the evidence.** Confirm the practice disclosure is synthetic and the reference returns the controlled result.
4. **Reach the lab-specific conclusion.** Retest allowed health behavior and document the expected 200-to-404 change.
5. **Check the expected result.** Behavior changes from synthetic-data response 200 to controlled 404. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-00`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Compare `/public-config` on the training target and hardened reference.
3. **Write the baseline result.** Compare observations to this acceptance statement: Behavior changes from synthetic-data response 200 to controlled 404. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
