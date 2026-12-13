# Surrender — R29: DMZ capstone

`verify_matrix.py --mode full` should return practice/reference: health `200/200`, owner `200/200`, cross-owner `200/403`, anonymous `200/403`. Correlate only fixed `trace_id` values and `SYNTHETIC` labels. Report that only gateways publish `127.0.0.1:8084/8085`; APIs are on `application` with no host ports. Hand off remediation to Blue/Purple and validate the independent retest.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-29`; read the guide's stated stop condition.
2. **Perform the first task.** Start Red 29 and run the fixed full DMZ matrix.
3. **Analyze the evidence.** Join gateway/API logs only by trace ID and diagram the two internal zones.
4. **Reach the lab-specific conclusion.** Report practice/reference differences, hand off to Blue/Purple, and close after independent retest.
5. **Check the expected result.** Report loopback scope, synthetic evidence, practice exposure, reference 403, and network diagram; backend services remain unpublished. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-29`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `red-29`, run the full fixed matrix, correlate only selected-profile logs, hand off to Blue 29 and Purple 29 for decision and retest.
3. **Write the baseline result.** Compare observations to this acceptance statement: Report loopback scope, synthetic evidence, practice exposure, reference 403, and network diagram; backend services remain unpublished. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
