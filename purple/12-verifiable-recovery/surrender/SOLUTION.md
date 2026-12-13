# Surrender — P12: Purple containment and recovery validation

Run D1 through D4 both without controls and with `--isolate WS-01 --protect-backup`. Verify that only virtual events involving those controls are marked blocked, two virtual impacts remain in the application/file zones, and unrelated evidence events remain visible. Add a second controlled run isolating APP-01 and FILE-01, then document the availability trade-off rather than treating maximum isolation as automatically correct.

Validate benign backup activity does not trigger the same response, delayed telemetry is ordered by event time while preserving arrival order, and missing `E012` is reported as an evidence gap. A passing retest verifies simulator logic only; real recovery requires separate authorized backup testing.
