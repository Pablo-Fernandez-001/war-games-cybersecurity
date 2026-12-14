# Purple 35 — Solution (spoiler)

Only open this after attempting the lab.

## Validation

```powershell
python .\src\labs\dmz-range\verify_matrix.py --mode full
```

| Case | Practice (:8084) | Reference (:8085) |
|---|---|---|
| Owner reads own object | 200 | 200 |
| Cross-owner read | **200 (breach)** | **403 (fixed)** |
| Anonymous | 401 | 401 |

Both APIs remain **unpublished** (no host port); only the gateways listen on loopback
(`:8084`, `:8085`). The fix is object-level authorization in the API, enforced on top of
segmentation.

## Acceptance matrix & sign-off

Sign-off = reference denies cross-owner (`403`), preserves owner (`200`), rejects
anonymous (`401`), and the backend stays unpublished. Residual risk: the gateway is the
pivot; segmentation hid the port but the authorization bug was still reachable through
it — **network controls are not access controls**.

## Defense-in-depth (expert)

Even with authorization fixed: add gateway request validation and rate limiting, mTLS
from gateway to backend, and detection on repeated cross-owner attempts (which is exactly
what Blue would alert on). **Lesson:** segmentation + authorization + monitoring together
— no single layer is sufficient.
