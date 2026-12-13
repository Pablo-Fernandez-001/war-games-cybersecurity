# Surrender — 17: Synthetic secret handling

**Expected reasoning:** Do not copy values to external systems; real secrets must not appear in logs. Reference artifact: `../../src/labs/synthetic/data/records.jsonl`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to identify fictional values and design a safe handling workflow.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/data/records.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Read `src/labs/synthetic/data/records.jsonl` and keep the `SYNTHETIC` labels.
3. **Analyze the evidence.** Classify each field as necessary, sensitive-looking, or redundant.
4. **Reach the lab-specific conclusion.** Propose minimization, retention, and redaction without exporting values.
5. **Check the expected result.** Do not copy values to external systems; real secrets must not appear in logs. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/data/records.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Classify `SYNTHETIC` fields; propose rotation and deletion for a hypothetical case.
3. **Write the baseline result.** Compare observations to this acceptance statement: Do not copy values to external systems; real secrets must not appear in logs. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
