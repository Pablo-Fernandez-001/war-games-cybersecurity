# Surrender — R27: Kubernetes posture

All six events are synthetic. Prioritize the cluster-scoped binding with a `*/*` rule (`kube-003/004`); then limit automatic tokens (`kube-002`), require a non-root context and disable escalation (`kube-001`), verify image provenance (`kube-005`), and define default-deny with minimal exceptions (`kube-006`). No event proves abuse or cluster access.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Read `kubernetes-audit.jsonl` and group events by cluster, namespace, and principal.
3. **Analyze the evidence.** Rank broad RBAC, token mounting, workload security, image provenance, and network-policy gaps.
4. **Reach the lab-specific conclusion.** Recommend least privilege and verification criteria; do not contact a cluster.
5. **Check the expected result.** Recommend least privilege, non-root context, provenance review, and default network policy; contact no cluster. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Review `kubernetes-audit.jsonl`; rank excessive permissions, mounted token, unsigned image, and missing policy by impact and evidence.
3. **Write the baseline result.** Compare observations to this acceptance statement: Recommend least privilege, non-root context, provenance review, and default network policy; contact no cluster. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
