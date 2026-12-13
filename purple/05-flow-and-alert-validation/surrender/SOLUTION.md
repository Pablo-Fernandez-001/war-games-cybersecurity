# Surrender — 05: Flow validation

**Expected reasoning:** Flag the pattern for review, not as confirmed attack. Reference artifact: `../../src/labs/synthetic/network/flows.csv`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to test a detection hypothesis on offline data.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/network/flows.csv`; read the guide's stated stop condition.
2. **Perform the first task.** Test the flow-based hypothesis against the suspicious and benign sample rows.
3. **Analyze the evidence.** Record the rule's positive and negative outcomes.
4. **Reach the lab-specific conclusion.** Revise the threshold if the benign sequence alerts; keep the conclusion at review, not confirmed attack.
5. **Check the expected result.** Flag the pattern for review, not as confirmed attack. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/network/flows.csv`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Compare `client-B` sequence with a benign event and note false positives.
3. **Write the baseline result.** Compare observations to this acceptance statement: Flag the pattern for review, not as confirmed attack. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
