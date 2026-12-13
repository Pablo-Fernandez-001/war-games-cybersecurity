# Surrender — B14: Ransomware-like behavior simulation

Run the fixed D4 replay. Baseline reports four `simulated_impact_only` virtual records. `E003` is benign scheduled backup activity; `E006` marks missing telemetry; `E009` arrives late with an earlier timestamp; the absent `E012` is a sequence gap, not proof of deletion. Preserve event IDs and state uncertainty rather than attributing intent.

Compare with `--isolate WS-01 --protect-backup`: the simulator blocks the virtual WS-01 events and backup-zone events, leaving two virtual impacts on APP-01 and FILE-01. This is a deterministic counterfactual, not real encryption or containment. Recommend proportionate segmentation, independent backup validation, and positive/negative detection tests; do not infer actual service availability.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `blue-14`; read the guide's stated stop condition.
2. **Perform the first task.** Replay Blue 14 at D1–D4 and preserve event IDs in arrival order.
3. **Analyze the evidence.** Compare the four baseline virtual impacts with `--isolate WS-01 --protect-backup`.
4. **Reach the lab-specific conclusion.** Treat E003 as benign, E006 as a telemetry gap, E009 as delayed, and absent E012 as uncertainty.
5. **Check the expected result.** Explain alert confidence, false-positive tradeoffs, containment scope, and recovery evidence; only virtual state changes. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Blue.** Preserve source IDs and uncertainty, state confidence and reversible containment, then identify the evidence needed for closure.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `blue-14`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Run stages D1–D4; correlate synthetic process, trust-edge, impact, and recovery events. Compare baseline with `--isolate` and `--protect-backup` counterfactuals.
3. **Write the baseline result.** Compare observations to this acceptance statement: Explain alert confidence, false-positive tradeoffs, containment scope, and recovery evidence; only virtual state changes. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Blue analysis.** Correlate only the lab's documented identifiers and timestamps. Record missing, late, and contradictory evidence as uncertainty rather than proof. Make the detection fire on the expected synthetic signal but not the benign control; choose reversible containment and state its scope.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
