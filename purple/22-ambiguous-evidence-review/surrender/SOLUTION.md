# Surrender — 22: Purple review of ambiguous evidence

**Expected reasoning:** Distinguish practice from reference, retain version uncertainty, and do not label an anomaly a confirmed intrusion. Reference artifact: `../../src/labs/cert-prep/evidence`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to resolve conflicts among logs, flows, and policy without over-interpreting evidence.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence`; read the guide's stated stop condition.
2. **Perform the first task.** Read the scope, event, and flow package without merging uncertain records.
3. **Analyze the evidence.** Classify facts, hypotheses, contradictions, and missing evidence separately.
4. **Reach the lab-specific conclusion.** Have an independent reviewer confirm the confidence level before deciding remediation.
5. **Check the expected result.** Distinguish practice from reference, retain version uncertainty, and do not label an anomaly a confirmed intrusion. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Review the shared package, compare Red/Blue conclusions, and document confidence, limits, and pending tests; do not run a retest.
3. **Write the baseline result.** Compare observations to this acceptance statement: Distinguish practice from reference, retain version uncertainty, and do not label an anomaly a confirmed intrusion. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
