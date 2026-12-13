# Surrender — B26: Kubernetes hunt

Sort `kube-001` through `kube-006` by time and group by cluster, namespace, and principal. Prioritize the cluster-scoped `*/*` rule (`kube-003/004`), then privilege/token settings (`kube-001/002`), unsigned image (`kube-005`), and missing default-deny (`kube-006`). This is posture evidence, not proof of exploitation; note missing authorization and provenance logs.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Read Kubernetes audit events and sort by time, principal, and namespace.
3. **Analyze the evidence.** Prioritize wildcard cluster permissions, token settings, image provenance, and missing policy.
4. **Reach the lab-specific conclusion.** Separate posture gaps from evidence of exploitation and list missing logs.
5. **Check the expected result.** Prioritize broad cluster-scope rules and missing approval; note absent signals and preventive actions without attribution. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/kubernetes-audit.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Analyze `kubernetes-audit.jsonl`, build a timeline, link conclusions to event IDs, and separate risk from confirmed abuse.
3. **Write the baseline result.** Compare observations to this acceptance statement: Prioritize broad cluster-scope rules and missing approval; note absent signals and preventive actions without attribution. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
