# Surrender — B14: Ransomware-like behavior simulation

Run the fixed D4 replay. Baseline reports four `simulated_impact_only` virtual records. `E003` is benign scheduled backup activity; `E006` marks missing telemetry; `E009` arrives late with an earlier timestamp; the absent `E012` is a sequence gap, not proof of deletion. Preserve event IDs and state uncertainty rather than attributing intent.

Compare with `--isolate WS-01 --protect-backup`: the simulator blocks the virtual WS-01 events and backup-zone events, leaving two virtual impacts on APP-01 and FILE-01. This is a deterministic counterfactual, not real encryption or containment. Recommend proportionate segmentation, independent backup validation, and positive/negative detection tests; do not infer actual service availability.
