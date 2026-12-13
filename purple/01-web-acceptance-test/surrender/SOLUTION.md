# Surrender — 01: Web acceptance test

**Expected reasoning:** The test is repeatable and contacts no host outside loopback.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to define one shared test for finding and remediation.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-01`; read the guide's stated stop condition.
2. **Perform the first task.** Agree on one observable acceptance criterion before testing.
3. **Analyze the evidence.** Run it against the documented target and record status/evidence.
4. **Reach the lab-specific conclusion.** Repeat it after remediation and ensure no route outside loopback is contacted.
5. **Check the expected result.** The test is repeatable and contacts no host outside loopback. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-01`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Agree on observed result, expected signal, and closure evidence across teams.
3. **Write the baseline result.** Compare observations to this acceptance statement: The test is repeatable and contacts no host outside loopback. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
