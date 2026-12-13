# Practice API (fictional data)

Training service for `red/20` and `purple/20`. It uses two synthetic records, two fixed lab tokens, and read-only GET routes. The initial mode intentionally omits an authorization check between records; `secure` mode implements the reference policy.

- `http://127.0.0.1:8082`: practice service with an incomplete control.
- `http://127.0.0.1:8083`: corrected reference (only in the Purple 20 profile).
- `check_matrix.py`: fixed tests with no configurable host or path.
- `compare_matrix.py`: compares only the two local ports above.
- `tests/test_api.py`: server unit tests.

All names, tokens, and records are fictional. Do not modify scripts to target other systems. Service events omit tokens and record contents.
