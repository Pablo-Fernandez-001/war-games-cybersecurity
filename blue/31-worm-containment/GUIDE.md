# Blue 31 — Worm outbreak: patient zero and containment

**Difficulty D4 · Depth T3 · ~150 min**

A synthetic worm propagated across a flat virtual network. Your job: find where it
started, tell it apart from a *benign* host that also contacts many machines, and
prove that the containment you choose actually stops the spread.

> **Scope and safety.** No real network exists; the "infection" is an in-memory
> edge list. The container runs networkless, non-root, read-only.

## 1. Detonate and capture

```powershell
.\src\scripts\start-lab.ps1 -Team blue -Number 31
python .\src\labs\malware-range\simulator.py --scenario worm > outbreak.json
```

## 2. Read the graph

Each `virtual_contact` event is an infection edge `source → host`. Build the graph.

- **Patient zero** is the infected host with **no inbound infection edge** — nobody
  infected it. Find it by elimination.
- **The decoy:** one host contacts several others via `benign_admin_push`
  (`source: ADMIN`). High fan-out looks worm-like but is a routine patch push.
  Do **not** confuse infection edges with benign administration. Distinguish them
  by `kind`.

## 3. Prove containment

Pick the host to isolate so the outbreak cannot spread. Then verify by re-running
propagation with that host removed:

```powershell
python .\src\labs\malware-range\verify.py worm --patient-zero <host> --contain <host>
```

**Acceptance:** `PASS` — patient zero is correct *and* the verifier shows the
infected set collapses (at most the isolated host remains) after containment.
Compare the "infected without containment" and "infected after isolating" lines.

## Expert gauntlet (optional, D4/T3)

Containing patient zero works only if you catch it early. Write: (a) the earliest
telemetry signal that distinguishes worm propagation from the `ADMIN` push, (b) a
segmentation control that would cap blast radius even if you miss patient zero,
and (c) a one-line detection rule. Hand the rule to Purple 30 for validation.
## Checklist - what is required and what you got right

Tick each item before you consider this lab done:

- [ ] Prerequisites met; scope and synthetic evidence recorded
- [ ] Objective completed (the steps above carried out end to end)
- [ ] Acceptance met: `PASS` — patient zero is correct *and* the verifier shows the
- [ ] Result checked against `surrender/SOLUTION.md`
- [ ] Short write-up: what you did, the evidence, and the residual risk
