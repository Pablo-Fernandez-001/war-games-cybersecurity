# Surrender — 08: Assembly review

**Expected reasoning:** Describe an addition function and note analysis limits. Reference artifact: `../../src/labs/synthetic/reverse/sum_x86_64.s`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to review an independent interpretation of a benign example.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/reverse/sum_x86_64.s`; read the guide's stated stop condition.
2. **Perform the first task.** Compare Red's and Blue's static register/branch annotations.
3. **Analyze the evidence.** Resolve disagreement by tracing the source instructions in order.
4. **Reach the lab-specific conclusion.** Approve a conclusion limited to the function and record that it was not executed.
5. **Check the expected result.** Describe an addition function and note analysis limits. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/reverse/sum_x86_64.s`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Compare Red and Blue register analysis and record discrepancies.
3. **Write the baseline result.** Compare observations to this acceptance statement: Describe an addition function and note analysis limits. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
