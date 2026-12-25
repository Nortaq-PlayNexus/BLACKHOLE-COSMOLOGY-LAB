# Frontier Programme Phase II — additive research workspace

Branch: `research/v22-frontier-phase-II` (from v21 commit `e0a4e13`). Additive workspace `research/v22_frontier_phase_II/`; no published archive or historical file is modified.

**Verdict:** Phase II establishes rigorous obstructions, conditional reductions and minimal models for the five frontier targets, but **none of the five full establishments is complete**. See `PHASE_II_FINAL_REPORT.md` and `PHASE_II_STATUS_REGISTER.json`.

## Structure

- `baseline/BASELINE_AUDIT.json` — v14.0.0 archive/manifest/assets and preservation audit (all PASS).
- `workstream_A/` — fundamental spin-fluid action screening: A1 algebraic NO-GO, A2 Dirac completion, A3 derivative toy NO-GO.
- `workstream_B/` — nonlinear constraint closure: toy Dirac–Bergmann second-class pair; full nonlinear closure OPEN/BLOCKED.
- `workstream_C/` — non-ideal transport: Frenkel projector + Maxwell–Cattaneo telegraph model, causal/hyperbolic conditions.
- `workstream_D/` — inhomogeneous bounce: effective scalar pathology/no-go, tensor/vector classification, no full nonlinear solution.
- `workstream_E/` — junction/horizon: δ² obstruction, generalized RC extrinsic-curvature identity, formal finite-jump conditions.
- `cross_programme_consistency/` — CP-01..CP-08 consistency register with contradictions/blockers.
- `independent_verification/` — verification script, results JSON, tests, log.
- `PHASE_II_FINAL_REPORT.md`, `PHASE_II_STATUS_REGISTER.json`.

## Reproduce verification

```text
python -B -X utf8 research/v22_frontier_phase_II/baseline/audit_baseline.py
python -B -X utf8 research/v22_frontier_phase_II/independent_verification/verify_phase_ii.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v22_frontier_phase_II/independent_verification/test_phase_ii.py
```

No new Zenodo version prepared or published; v14.0.0 (`10.5281/zenodo.25617486`) remains the latest published baseline. No claim of complete fundamental spin-fluid action, full nonlinear EC closure, complete non-ideal transport, full inhomogeneous bounce or horizon/junction solution is made.
