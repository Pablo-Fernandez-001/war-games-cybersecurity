# Surrender — B28: AI triage

`ai-002` confirms valid scope, `ai-003` denies the tool, `ai-004` redacts sensitive fields, and `ai-006` requests review because `ai-005` lacks context. Safely escalate the ambiguous case and retain minimal metadata. Do not infer leakage or attempt to bypass policy.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/ai-service-events.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Read the synthetic AI-service event file in chronological order.
3. **Analyze the evidence.** Identify authorization denial, redaction, and the event requiring human review.
4. **Reach the lab-specific conclusion.** Escalate the ambiguous event with minimal metadata; do not test bypasses.
5. **Check the expected result.** Recognize tool denial, redaction, and escalation; the dataset contains no exploit prompts or real data. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/ai-service-events.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Analyze `ai-service-events.jsonl`; identify safe decisions, missing context, and the point requiring human review.
3. **Write the baseline result.** Compare observations to this acceptance statement: Recognize tool denial, redaction, and escalation; the dataset contains no exploit prompts or real data. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
