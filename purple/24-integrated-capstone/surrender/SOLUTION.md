# Surrender — P24: Integrated capstone

Implement the minimum policy in `starter.py`:

```python
def may_read_record(subject, owner):
    return (
        isinstance(subject, str)
        and bool(subject.strip())
        and isinstance(owner, str)
        and bool(owner.strip())
        and subject == owner
    )
```

Run the tests from `purple/24-integrated-capstone`. They should allow owner reads and deny empty identity, empty owner, and cross-owner reads. Then:

1. Run `python src\labs\cert-prep\verify_controls.py --full`.
2. Process events with the Blue 23 solution; correlate only pairs matching both `run_id` and `trace_id`.
3. Link HTTP statuses, policy, events, and flows in the ticket; hand off the finding to Blue and verify the independent retest.

Expected result: practice logs cross-owner 200 and the reference denies it with 403; the exposed synthetic web route is hidden in the reference; owner 200 and anonymous 401 are preserved. Do not infer intent or expand the lab's fixed targets.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-24`; read the guide's stated stop condition.
2. **Perform the first task.** Run the full cert-prep verifier and complete the Red/Blue/Purple handoff.
3. **Analyze the evidence.** Correlate only matching run/trace IDs and verify the API/web reference controls.
4. **Reach the lab-specific conclusion.** Require an independent retest, a residual-risk statement, and a closure owner.
5. **Check the expected result.** Link evidence across services, policy, logs, and tests; deny cross-owner/anonymous access, preserve owner access, pass reference regression, and document uncertainty/residual risk. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-24`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Complete `starter.py` so only the owner can read a record; run unit tests, fixed Red/Purple matrices, Blue 23 parsing, handoff, and positive/negative checks; submit technical and executive reports.
3. **Write the baseline result.** Compare observations to this acceptance statement: Link evidence across services, policy, logs, and tests; deny cross-owner/anonymous access, preserve owner access, pass reference regression, and document uncertainty/residual risk. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
