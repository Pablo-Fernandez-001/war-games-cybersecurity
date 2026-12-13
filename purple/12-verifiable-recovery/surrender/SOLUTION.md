# Surrender — P12: Purple containment and recovery validation

Run D1 through D4 both without controls and with `--isolate WS-01 --protect-backup`. Verify that only virtual events involving those controls are marked blocked, two virtual impacts remain in the application/file zones, and unrelated evidence events remain visible. Add a second controlled run isolating APP-01 and FILE-01, then document the availability trade-off rather than treating maximum isolation as automatically correct.

Validate benign backup activity does not trigger the same response, delayed telemetry is ordered by event time while preserving arrival order, and missing `E012` is reported as an evidence gap. A passing retest verifies simulator logic only; real recovery requires separate authorized backup testing.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `purple-12`; read the guide's stated stop condition.
2. **Perform the first task.** Run Purple 12 D1–D4 baseline and controlled replays.
3. **Analyze the evidence.** Verify only virtual actions touching isolated assets/backup are blocked.
4. **Reach the lab-specific conclusion.** Record evidence gaps and require a separate authorized real-backup test before claiming recovery.
5. **Check the expected result.** Show repeatable control results, bounded virtual isolation, residual impact, evidence gaps, and an independent recovery retest; do not claim real service availability. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Purple.** Record the control owner, expected allowed/denied outcomes, independent retest, regression result, and residual risk.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `purple-12`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Run stages D1–D4 in baseline and controlled modes; test positive, negative, benign-noise, delayed-event, and recovery cases.
3. **Write the baseline result.** Compare observations to this acceptance statement: Show repeatable control results, bounded virtual isolation, residual impact, evidence gaps, and an independent recovery retest; do not claim real service availability. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Purple analysis.** Give another role the acceptance criteria without revealing the expected answer. Verify that the legitimate case still succeeds, the unsafe case is blocked, and the benign near-match does not create an unjustified alert. Repeat after remediation and document regression results and residual risk.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
