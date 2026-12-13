**Spanish:** [Spoiler solution](SOLUCION.es.md)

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

Run the tests from `purple/24-capstone-integrado`. They should allow owner reads and deny empty identity, empty owner, and cross-owner reads. Then:

1. Run `python src\laboratorio\cert-prep\verify_controls.py --full`.
2. Process events with the Blue 23 solution; correlate only pairs matching both `run_id` and `trace_id`.
3. Link HTTP statuses, policy, events, and flows in the ticket; hand off the finding to Blue and verify the independent retest.

Expected result: practice logs cross-owner 200 and the reference denies it with 403; the exposed synthetic web route is hidden in the reference; owner 200 and anonymous 401 are preserved. Do not infer intent or expand the lab's fixed targets.
