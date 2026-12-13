# Surrender — 03: Event quality

**Expected reasoning:** Each record parses, includes an event type, and avoids sensitive data.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to validate basic integrity of structured logs.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `blue-03`; read the guide's stated stop condition.
2. **Perform the first task.** Read the supplied JSONL records one line at a time.
3. **Analyze the evidence.** Check JSON validity and required event fields; count malformed or incomplete rows.
4. **Reach the lab-specific conclusion.** Preserve the original and report data-quality failures separately from security alerts.
5. **Check the expected result.** Each record parses, includes an event type, and avoids sensitive data. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `blue-03`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Review JSONL, identify missing fields, and propose validation without storing secrets.
3. **Write the baseline result.** Compare observations to this acceptance statement: Each record parses, includes an event type, and avoids sensitive data. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
