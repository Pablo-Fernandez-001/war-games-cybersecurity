# Surrender — P26: Original Fix-the-Flag

For each package finding, define a corrected setting and test: `runAsNonRoot=true`, `allowPrivilegeEscalation=false`, automatic token mounting disabled unless justified, RBAC limited to specific resources/verbs and namespace, verified image provenance, and default-deny with documented exceptions. Deliver a proposed manifest and acceptance criteria; do not deploy a cluster or copy flags.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Review each synthetic Kubernetes finding and propose a corrected setting.
3. **Analyze the evidence.** Write positive/negative acceptance tests for RBAC, tokens, workload context, provenance, and network policy.
4. **Reach the lab-specific conclusion.** Approve the fix plan only when each test maps to evidence; do not deploy a cluster.
5. **Check the expected result.** Cover non-root, least privilege, optional token mounting, scoped RBAC, image provenance, and default-deny with verifiable evidence. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Use `kubernetes-audit.jsonl`; propose hardened manifests and an acceptance test per finding without starting a cluster or copying challenges.
3. **Write the baseline result.** Compare observations to this acceptance statement: Cover non-root, least privilege, optional token mounting, scoped RBAC, image provenance, and default-deny with verifiable evidence. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
