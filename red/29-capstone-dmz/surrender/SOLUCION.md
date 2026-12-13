**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — R29: DMZ capstone

`verify_matrix.py --mode full` should return practice/reference: health `200/200`, owner `200/200`, cross-owner `200/403`, anonymous `200/403`. Correlate only fixed `trace_id` values and `SYNTHETIC` labels. Report that only gateways publish `127.0.0.1:8084/8085`; APIs are on `application` with no host ports. Hand off remediation to Blue/Purple and validate the independent retest.
