# Surrender — B25: DMZ detection

Run the fixed matrix and correlate gateway/API events by `trace_id`. For `dmz-cross-owner`, practice records 200 and reference 403; `dmz-owner` remains 200 on both. Distinguish observed status from risk: practice permits a cross-owner identity. Events record synthetic identity, status, and trace, not the record body. APIs have no host-published ports.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `blue-25`; read the guide's stated stop condition.
2. **Perform the first task.** Start Blue 25, run the full fixed matrix, and inspect Compose logs.
3. **Analyze the evidence.** Join gateway/API events by trace ID; compare practice and hardened statuses.
4. **Reach the lab-specific conclusion.** Report the cross-owner practice event, preserve owner success, and keep backend APIs private.
5. **Check the expected result.** Record practice 200 versus reference 403 for cross-owner access, preserve owner 200, omit sensitive bodies, and keep backend unpublished. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `blue-25`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `blue-25`, run the fixed full matrix, inspect Compose logs, and correlate trace ID, decision, and zone.
3. **Write the baseline result.** Compare observations to this acceptance statement: Record practice 200 versus reference 403 for cross-owner access, preserve owner 200, omit sensitive bodies, and keep backend unpublished. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
