# Surrender — 00: Duckling: event triage

**Expected reasoning:** Sensitive reading is simulated; gather context before escalation. Reference artifact: `../../src/labs/blue/data/events.jsonl`. Use only data labeled synthetic.

A strong response respects scope, distinguishes facts from hypotheses, proposes proportionate mitigation, and defines a reproducible retest. The objective is to read synthetic events and distinguish an alert from a confirmed incident.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `blue-00`; read the guide's stated stop condition.
2. **Perform the first task.** Run the Blue 00 analyzer on `src/labs/blue/data/events.jsonl`.
3. **Analyze the evidence.** Check event counts, simulated sensitive-read alerts, and `SYNTHETIC` labels.
4. **Reach the lab-specific conclusion.** Escalate only the simulated read for context; do not claim a real breach.
5. **Check the expected result.** Sensitive reading is simulated; gather context before escalation. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `blue-00`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Run the local analyzer and verify counts and the `SYNTHETIC` label.
3. **Write the baseline result.** Compare observations to this acceptance statement: Sensitive reading is simulated; gather context before escalation. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
