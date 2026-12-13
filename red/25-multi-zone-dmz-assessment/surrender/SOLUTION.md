# Surrender — R25: Multi-zone DMZ assessment

1. In `compose.yaml`, confirm only `dmz-gateway-practice` publishes `127.0.0.1:8084`; `dmz-api-practice` has no `ports` and belongs only to the `application` network.
2. Run `verify_matrix.py --mode practice`. Health, owner, cross-owner, and anonymous cases return 200 on this intentionally vulnerable target. Cross-owner/anonymous reads of `SYNTHETIC-ALPHA` are the finding, not secure authorization.
3. The fix must verify identity and ownership before returning the record; hiding the route or backend is insufficient.
4. Purple 25 retests the reference: owner remains 200, cross-owner is 403, and anonymous is 403. The practice gateway serves only the documented loopback scope.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-25`; read the guide's stated stop condition.
2. **Perform the first task.** Start `red-25` and run the DMZ matrix in practice mode.
3. **Analyze the evidence.** Draw gateway and API network membership from Compose.
4. **Reach the lab-specific conclusion.** Report the cross-owner case and confirm the API has no published host port.
5. **Check the expected result.** Only the gateway publishes loopback port 8084; the API has no published port; practice returns 200 for the synthetic cross-owner case. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-25`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `red-25`; diagram the DMZ/application zones from Compose and run `verify_matrix.py --mode practice`. Do not scan or change the fixed target.
3. **Write the baseline result.** Compare observations to this acceptance statement: Only the gateway publishes loopback port 8084; the API has no published port; practice returns 200 for the synthetic cross-owner case. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
