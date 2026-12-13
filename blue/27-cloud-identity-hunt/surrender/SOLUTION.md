# Surrender — B27: Cloud identity hunt

The relevant sequence is `iam-003` scoped read, `iam-004` tenant-admin privilege, and `iam-005` missing approval. Group by `principal=service-demo`, tenant, and time; alert on a privilege change without a ticket. `analyst-7` is a separate identity; its logins neither attribute the change nor prove compromise.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Group cloud identity events by principal, time, tenant, and ticket.
3. **Analyze the evidence.** Compare effective permissions and locate the unapproved privilege change.
4. **Reach the lab-specific conclusion.** Write an alert hypothesis and benign alternative without asserting compromise.
5. **Check the expected result.** A service principal gains tenant scope without an approved ticket; this is a prioritized hypothesis, not proof of intrusion. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Group `cloud-identity-events.jsonl` by principal; compare permissions, time window, and change ticket.
3. **Write the baseline result.** Compare observations to this acceptance statement: A service principal gains tenant scope without an approved ticket; this is a prioritized hypothesis, not proof of intrusion. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
