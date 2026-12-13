# Surrender — B29: SOC DMZ capstone

Expected matrix: `200/200` for health and owner, `200/403` for cross-owner, and `200/403` for anonymous (practice/reference). Join logs only by `trace_id`, preserve event IDs, and retain `SYNTHETIC` labels. Create a ticket with scope, decision, corrective control, owner, and retest. Do not infer intent; practice status 200 demonstrates only this case's authorization flaw.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `blue-29`; read the guide's stated stop condition.
2. **Perform the first task.** Start Blue 29 and run the full fixed matrix.
3. **Analyze the evidence.** Correlate practice/reference logs by trace ID and preserve event IDs.
4. **Reach the lab-specific conclusion.** Create a ticket with containment decision, corrective control, independent retest, and residual risk.
5. **Check the expected result.** Link practice case, corrected reference, event IDs, scope, and residual risk; retest allowed and denied access without expanding targets. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `blue-29`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `blue-29`, run the full verifier, correlate logs by trace ID, and give Purple 29 a control recommendation and closure criterion.
3. **Write the baseline result.** Compare observations to this acceptance statement: Link practice case, corrected reference, event IDs, scope, and residual risk; retest allowed and denied access without expanding targets. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
