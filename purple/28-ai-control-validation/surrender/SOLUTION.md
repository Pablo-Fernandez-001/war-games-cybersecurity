# Surrender — P28: Purple AI validation

Positive tests should allow retrieval within the tenant and an authorized tool. Negative tests should deny cross-tenant access and unauthorized tools, redact email/account IDs, and escalate missing context. Link each decision to logs `ai-002` through `ai-006`; include no evasion prompts or personal data.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/ai-service-events.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Test synthetic retrieval, tool authorization, redaction, and human-review cases.
3. **Analyze the evidence.** Compare allow/deny decisions with Blue's evidence and privacy requirements.
4. **Reach the lab-specific conclusion.** Approve only when allowed cases work, denied cases remain blocked, and logs minimize data.
5. **Check the expected result.** Each safe decision has an observable signal; missing context is escalated without evasion or attack prompts. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/ai-service-events.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Review `ai-service-events.jsonl`; define positive/negative cases for scope, tool authorization, redaction, and human escalation.
3. **Write the baseline result.** Compare observations to this acceptance statement: Each safe decision has an observable signal; missing context is escalated without evasion or attack prompts. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
