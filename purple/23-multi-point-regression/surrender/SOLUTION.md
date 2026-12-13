# Surrender — 23: Multi-point regression

**Expected reasoning:** Reference hides synthetic configuration, allows owner reads, denies cross-owner/anonymous access, and uses only four fixed loopback ports. Reference artifact: `../../src/labs/cert-prep/README.md`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to verify positive and negative controls across two local applications.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-23`; read the guide's stated stop condition.
2. **Perform the first task.** Start Purple 23 and run the fixed multi-point test suite.
3. **Analyze the evidence.** Verify each control before and after remediation with one positive and one negative case.
4. **Reach the lab-specific conclusion.** Record a non-regression result and preserve traceable synthetic evidence.
5. **Check the expected result.** Reference hides synthetic configuration, allows owner reads, denies cross-owner/anonymous access, and uses only four fixed loopback ports. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-23`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `purple-23`; run the full fixed verifier and explain each practice/reference web/API difference with evidence.
3. **Write the baseline result.** Compare observations to this acceptance statement: Reference hides synthetic configuration, allows owner reads, denies cross-owner/anonymous access, and uses only four fixed loopback ports. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
