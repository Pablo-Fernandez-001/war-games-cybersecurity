# Surrender — P27: Cloud identity cycle

Allow only project-resource reads with a minimum role. Reject tenant-wide `resource.admin` without an approved ticket (`iam-004/005`). Blue detects the change by principal/time; Red documents the control without calling a cloud provider; Purple validates approval, scope, and retest against the synthetic sequence.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Compare the synthetic IAM change with approval and least-privilege requirements.
3. **Analyze the evidence.** Have Blue verify the alert and Red check the policy boundary on paper.
4. **Reach the lab-specific conclusion.** Retest the approval path and record who owns residual risk; call no provider.
5. **Check the expected result.** Red, Blue, and Purple share principal/time window; remediation requires least privilege and traceable approval, with no real accounts or APIs. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Compare `cloud-identity-events.jsonl` with approval policy; accept a scoped change and reject tenant-wide scope without a ticket.
3. **Write the baseline result.** Compare observations to this acceptance statement: Red, Blue, and Purple share principal/time window; remediation requires least privilege and traceable approval, with no real accounts or APIs. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
