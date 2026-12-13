# Surrender — R28: Cloud identity

`service-demo` changes from `resource.read` in `project-demo` to `resource.admin` in `tenant-demo` (`iam-003/004`); the approval record (`iam-005`) is missing. `analyst-7` has successful MFA from a managed device (`iam-001/006`), which does not establish a connection to the change. Recommend restricting permissions to the required resource, requiring an approved ticket, and retesting the policy on paper.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl`; read the guide's stated stop condition.
2. **Perform the first task.** Group `cloud-identity-events.jsonl` by principal, tenant, time, and ticket.
3. **Analyze the evidence.** Compare the permission before and after each change and locate missing approval evidence.
4. **Reach the lab-specific conclusion.** Report the unapproved tenant-wide change as a control gap, not proof of misuse.
5. **Check the expected result.** A tenant-wide administrative change without approval is a control gap, not proof of misuse or real identity. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the supplied artifact `../../src/labs/cert-prep/evidence/cloud-identity-events.jsonl`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Correlate `cloud-identity-events.jsonl` by principal, time, and ticket; report the privilege finding and missing evidence.
3. **Write the baseline result.** Compare observations to this acceptance statement: A tenant-wide administrative change without approval is a control gap, not proof of misuse or real identity. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
