# Blue 31 — Solution (spoiler)

Only open this after attempting the lab.

## Infection graph

Edges (`kind: virtual_contact`): H3→H1, H3→H5, H1→H2, H5→H6, H2→H4, H6→H7, H4→H8.

- Inbound-infected hosts: H1, H2, H4, H5, H6, H7, H8.
- **`H3` has no inbound infection edge → patient zero.**
- `ADMIN` events are `kind: benign_admin_push` (a patch fan-out), **not** infection
  edges. `ADMIN` is the decoy; it never infects anyone.

Without containment, all eight hosts (H1–H8) are infected.

## Containment

```powershell
python .\src\labs\malware-range\verify.py worm --patient-zero H3 --contain H3
# infected without containment: [H1..H8]
# infected after isolating H3: []
# PASS
```

Naming `ADMIN` fails: it is neither patient zero nor on the infection path, so
isolating it changes nothing.

**Real-world lesson:** patient zero is found by reachability (who has no inbound
infection), and the durable control is **segmentation** — it caps blast radius
even when you identify patient zero late.
