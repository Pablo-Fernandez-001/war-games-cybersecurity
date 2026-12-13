**Spanish:** [Spoiler solution](SOLUCION.es.md)

# Surrender — R25: Multi-zone DMZ assessment

1. In `compose.yaml`, confirm only `dmz-gateway-practice` publishes `127.0.0.1:8084`; `dmz-api-practice` has no `ports` and belongs only to the `application` network.
2. Run `verify_matrix.py --mode practice`. Health, owner, cross-owner, and anonymous cases return 200 on this intentionally vulnerable target. Cross-owner/anonymous reads of `SYNTHETIC-ALPHA` are the finding, not secure authorization.
3. The fix must verify identity and ownership before returning the record; hiding the route or backend is insufficient.
4. Purple 25 retests the reference: owner remains 200, cross-owner is 403, and anonymous is 403. The practice gateway serves only the documented loopback scope.
