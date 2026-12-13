# Surrender — 02: Demo configuration

**Expected reasoning:** The public configuration and debug flag illustrate exposure; the value is marked synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to identify intentional disclosure of fictional data.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-02`; read the guide's stated stop condition.
2. **Perform the first task.** Request `/public-config` on the local practice service.
3. **Analyze the evidence.** Identify the disclosed debug setting and `DEMO-NOT-A-SECRET` marker.
4. **Reach the lab-specific conclusion.** Report synthetic configuration exposure, not a real credential or proven compromise.
5. **Check the expected result.** The public configuration and debug flag illustrate exposure; the value is marked synthetic. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-02`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Request `/public-config` only from the local target and explain why `DEMO-NOT-A-SECRET` is not a credential.
3. **Write the baseline result.** Compare observations to this acceptance statement: The public configuration and debug flag illustrate exposure; the value is marked synthetic. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
