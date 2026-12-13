# Surrender — 23: Local multi-point verification

**Expected reasoning:** Reproduce only expected local statuses and label evidence; report differences without expansive retries. Reference artifact: `../../src/labs/cert-prep/README.md`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to run fixed tests on two local services and assess results without expanding scope.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-23`; read the guide's stated stop condition.
2. **Perform the first task.** Start Red 23 and run `python src/labs/cert-prep/verify_controls.py --practice`.
3. **Analyze the evidence.** Compare returned web/API outcomes with the acceptance criteria.
4. **Reach the lab-specific conclusion.** Save fixed-scope evidence and report mismatches without expanding requests.
5. **Check the expected result.** Reproduce only expected local statuses and label evidence; report differences without expansive retries. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-23`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Start `red-23` and run `python src\labs\cert-prep\verify_controls.py --practice`; compare the known web route and API matrix to acceptance criteria.
3. **Write the baseline result.** Compare observations to this acceptance statement: Reproduce only expected local statuses and label evidence; report differences without expansive retries. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
