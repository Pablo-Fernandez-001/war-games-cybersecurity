# Surrender — 09: Data minimization

**Expected reasoning:** Log no secrets; retain only necessary fields for a defined period. Reference artifact: `../../src/labs/synthetic/data/records.jsonl`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to reduce exposure risk in fictional telemetry.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/synthetic/data/records.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Read the synthetic records dataset and classify every field.
3. **Analyze the evidence.** Mark fields that are unnecessary or could expose identity if real.
4. **Reach the lab-specific conclusion.** Propose redaction, minimum retention, and a context-preserving report format.
5. **Check the expected result.** Log no secrets; retain only necessary fields for a defined period. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/synthetic/data/records.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Classify dataset fields and propose masking and retention.
3. **Write the baseline result.** Compare observations to this acceptance statement: Log no secrets; retain only necessary fields for a defined period. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
