# Surrender — 03: Offline flow analysis

**Expected reasoning:** Identify patterns and limitations, not a real identity or intrusion. Reference artifact: `../../src/labs/synthetic/network/flows.csv`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to analyze network metadata without generating traffic.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/network/flows.csv`; read the guide's stated stop condition.
2. **Perform the first task.** Open `src/labs/synthetic/network/flows.csv` without generating traffic.
3. **Analyze the evidence.** Group rows by source and order them by timestamp.
4. **Reach the lab-specific conclusion.** Describe the observed pattern and state why metadata cannot identify an actor.
5. **Check the expected result.** Identify patterns and limitations, not a real identity or intrusion. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/network/flows.csv`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Group synthetic sample rows by source and describe their timeline.
3. **Write the baseline result.** Compare observations to this acceptance statement: Identify patterns and limitations, not a real identity or intrusion. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
