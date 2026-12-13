# Surrender — 10: Network segmentation design

**Expected reasoning:** Distinguish host, loopback, internal networks, and `network_mode: none`.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to analyze an authorized topology without probing other networks.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the local/tabletop scope stated in the guide; read the guide's stated stop condition.
2. **Perform the first task.** Read `compose.yaml` and sketch service-to-network membership.
3. **Analyze the evidence.** Mark host-published loopback ports, internal networks, and networkless services.
4. **Reach the lab-specific conclusion.** Identify the gateway as the only multi-homed DMZ component and list any unnecessary exposure.
5. **Check the expected result.** Distinguish host, loopback, internal networks, and `network_mode: none`. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the exact local or tabletop scope stated in the guide. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Diagram Compose services and label local exposure, internal networks, and networkless services.
3. **Write the baseline result.** Compare observations to this acceptance statement: Distinguish host, loopback, internal networks, and `network_mode: none`. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
