# Red 36 — Solution (spoiler)

Only open this after attempting the lab.

## Zone map

- **Gateway** (`dmz-gateway-practice`): published on `127.0.0.1:8084`; multi-homed on the
  `dmz` and `application` internal networks. The only reachable surface.
- **Private API** (`dmz-api-practice`): **no** published port; only on the internal
  `application` network. Reachable exclusively through the gateway.

## Breach

```powershell
python .\src\labs\dmz-range\verify_matrix.py --mode practice
```

The practice API returns **200** for the synthetic cross-owner read (an object that
belongs to another owner) — **broken object-level authorization**. The breach path:

```
client → http://127.0.0.1:8084 (gateway) → internal application network → private API
```

Even though the API is unpublished, the gateway proxies to it, so the authorization flaw
is fully reachable from the host.

## Blast radius

A cross-owner read exposes another tenant's synthetic record. Because the gateway is the
pivot, an attacker who controls it can reach every object the API exposes. Network
segmentation hid the API's port but did **not** substitute for authorization — that is
the core lesson.

Remediation (implemented by the hardened reference, validated in Purple 35): the API must
enforce object ownership and return **403** for cross-owner access. Segmentation reduces
exposure; it is not an access-control substitute.
