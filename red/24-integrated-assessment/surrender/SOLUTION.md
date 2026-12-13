# Surrender — 24: Integrated assessment and handoff

**Expected reasoning:** Keep evidence minimal, distinguish practice from reference, set a closure criterion, and confirm owner access, cross-owner denial, and hardened web routes. Reference artifact: `../../src/labs/cert-prep/README.md`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to combine scope, web/api evidence, uncertainty, and coordinated retest in a local exercise.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-24`; read the guide's stated stop condition.
2. **Perform the first task.** Run `python src/labs/cert-prep/verify_controls.py --full` from Red 24.
3. **Analyze the evidence.** Correlate only records sharing both run and trace identifiers.
4. **Reach the lab-specific conclusion.** Write the finding, hand it to Blue 24, and require Purple 24's independent positive/negative retest.
5. **Check the expected result.** Keep evidence minimal, distinguish practice from reference, set a closure criterion, and confirm owner access, cross-owner denial, and hardened web routes. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-24`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: In `red-24`, run the fixed verifier, correlate traces only with the synthetic package, write a reproducible finding, hand it to Blue 24, and complete Purple 24 retest.
3. **Write the baseline result.** Compare observations to this acceptance statement: Keep evidence minimal, distinguish practice from reference, set a closure criterion, and confirm owner access, cross-owner denial, and hardened web routes. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
