# Surrender — 14: Static assembly analysis

**Expected reasoning:** The function adds two integers; the sample does not establish malicious behavior. Reference artifact: `../../src/labs/synthetic/reverse/sum_x86_64.s`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to trace registers and control flow in benign code.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/reverse/sum_x86_64.s`; read the guide's stated stop condition.
2. **Perform the first task.** Read `src/labs/synthetic/reverse/sum_x86_64.s` as text.
3. **Analyze the evidence.** Annotate argument registers, arithmetic instruction, and return register.
4. **Reach the lab-specific conclusion.** State the function's behavior and analysis limits; do not compile or execute it.
5. **Check the expected result.** The function adds two integers; the sample does not establish malicious behavior. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/reverse/sum_x86_64.s`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Annotate arguments and return value of the addition function without executing it.
3. **Write the baseline result.** Compare observations to this acceptance statement: The function adds two integers; the sample does not establish malicious behavior. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
