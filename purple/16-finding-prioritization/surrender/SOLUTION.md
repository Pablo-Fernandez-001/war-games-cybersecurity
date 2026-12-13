# Surrender — 16: Finding prioritization

**Expected reasoning:** Closure includes owner, date, residual risk, and evidence.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to agree on severity and remediation in context.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the local/tabletop scope stated in the guide; read the guide's stated stop condition.
2. **Perform the first task.** Compare candidate findings using impact, likelihood, exposure, and evidence quality.
3. **Analyze the evidence.** Record disagreements and the uncertainty that changes priority.
4. **Reach the lab-specific conclusion.** Choose a documented owner/date and define what evidence would change severity.
5. **Check the expected result.** Closure includes owner, date, residual risk, and evidence. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the exact local or tabletop scope stated in the guide. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Red presents impact, Blue presents controls, and Purple agrees on retest.
3. **Write the baseline result.** Compare observations to this acceptance statement: Closure includes owner, date, residual risk, and evidence. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
