# Surrender — 06: BLE and privacy

**Expected reasoning:** Do not identify real people or devices. Reference artifact: `../../src/labs/synthetic/bluetooth/advertisements.jsonl`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to validate cautious interpretation of ble records.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/bluetooth/advertisements.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Compare Red and Blue interpretations of UUID/RSSI records.
3. **Analyze the evidence.** Check whether either report infers identity or location without evidence.
4. **Reach the lab-specific conclusion.** Approve only privacy-safe conclusions and preserve the synthetic boundary.
5. **Check the expected result.** Do not identify real people or devices. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/bluetooth/advertisements.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Compare Red and Blue interpretations of UUID, RSSI, and source.
3. **Write the baseline result.** Compare observations to this acceptance statement: Do not identify real people or devices. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
