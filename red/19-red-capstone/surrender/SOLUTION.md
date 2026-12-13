# Surrender — R19: Red behavior simulation

The simulator's trust-edge evidence is `WS-01 → APP-01 → FILE-01 → BACKUP-01`. These are fictional asset IDs, not reachable hosts. Complete the D1–D4 progression by recording the authorized virtual scope, evidence gaps, benign backup activity, delayed event `E009`, and missing sequence ID `E012`.

Use the simulator's `--isolate` and `--protect-backup` flags only as virtual control inputs. A strong Red deliverable proposes a bounded validation plan, expected synthetic signals, stop conditions, and remediation; it contains no payload, exploit, real network test, or host-file action. The simulator makes no claims about real system compromise or recovery.

## Step-by-step solution to the base lab

1. **Set scope.** Use only the Compose profile `red-19`; read the guide's stated stop condition.
2. **Perform the first task.** Run Red 19 at D1, then D2, D3, and D4; note each new evidence complication.
3. **Analyze the evidence.** Compare baseline with `--isolate WS-01 --protect-backup` and count virtual impacts.
4. **Reach the lab-specific conclusion.** Map only fictional trust edges and submit a scoped test plan; no payloads or real hosts.
5. **Check the expected result.** Provide a threat-informed test plan, evidence map, and limitations; all actions affect only in-memory fictional assets. If your evidence differs, report the discrepancy; do not make it fit the expected answer.
6. **Finish as Red.** Write the finding with reproducible evidence, a benign alternative, the minimum root-cause fix, and a positive/negative retest.

## Step-by-step expert gauntlet solution

1. **Lock scope.** Use only the selected Compose profile `red-19`. Record the allowed target or artifact, the permitted actions, and a stop condition. Do not add a host, account, device, or external service.
2. **Reproduce the base case.** Complete this lab's exercise: Run stages D1–D4; diagram the virtual trust edges, identify evidence gaps, and propose in-scope control tests. Change only the simulator's virtual isolation controls.
3. **Write the baseline result.** Compare observations to this acceptance statement: Provide a threat-informed test plan, evidence map, and limitations; all actions affect only in-memory fictional assets. Keep event IDs, outputs, and assumptions; label synthetic evidence.
4. **Create a stress variant safely.** In a disposable copy or worksheet, add one benign near-match and one missing, delayed, or contradictory evidence item. Preserve the original and do not introduce real data or active payloads.
5. **Apply the Red analysis.** Separate the observed fact from the vulnerability claim; write the strongest benign alternative and the exact evidence that would rule it out. Keep the validation within the selected profile or provided artifact. Recommend the smallest root-cause fix, then repeat one permitted positive and one negative test.
6. **Retest both sides.** Re-run the positive case, the negative case, and the benign near-match against the documented scope. Confirm the expected control outcome, no unexplained regression, and that another reviewer can reproduce the result.
7. **Close with evidence.** Report the decision, control owner, remediation, test results, limitations, and residual uncertainty. Do not claim real-world impact from synthetic or tabletop evidence.
