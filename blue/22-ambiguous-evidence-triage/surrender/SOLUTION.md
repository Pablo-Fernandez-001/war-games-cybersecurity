# Surrender — 22: Ambiguous evidence triage

**Expected reasoning:** Identify the practice cross-owner case and version/run uncertainty; request more evidence before declaring an incident. Reference artifact: `../../src/labs/cert-prep/evidence`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to assess correlated signals with partially conflicting timestamps and results.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence`; read the guide's stated stop condition.
2. **Perform the first task.** Read the evidence package's scope, API/web events, and flow data.
3. **Analyze the evidence.** Normalize times and compare version/run/trace identifiers before correlation.
4. **Reach the lab-specific conclusion.** Build a confidence-rated timeline; state which records cannot be joined.
5. **Check the expected result.** Identify the practice cross-owner case and version/run uncertainty; request more evidence before declaring an incident. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Analyze the shared package and build a confidence-rated timeline; distinguish duplicates, benign noise, practice execution, and reference retest. Do not code or change controls.
3. **Write the baseline result.** Compare observations to this acceptance statement: Identify the practice cross-owner case and version/run uncertainty; request more evidence before declaring an incident. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
