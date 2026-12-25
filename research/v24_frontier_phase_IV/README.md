# Phase IV — Self-consistent Cartan-sourced planar wall check

Additive workspace on branch `research/v24-frontier-phase-IV` (from integration commit `4742805`). It hardens Phase III's arbitrary torsion-step planar wall example.

## Result

For a tangential spin step `S^{12}=1` in the fluid rest frame, the U-05a Cartan operator `A(β)` gives the induced torsion/contortion step. Combining it with the planar metric derivative jump (`Δf'=1`) in the delta-Einstein formula gives:

- torsion jump is nonzero for every tested `β = 0.5, 1, 2, 10, 10^6`;
- **the self-consistent torsion contribution to `G^δ_mixed` is exactly zero** (`max|ΔG|=0` for all tested β);
- all normal components vanish;
- torsion-free wall remains `diag(1, 1/2, 1/2, 0)`.

**Consequence:** The antisymmetric tangential contribution found in Phase III came from an arbitrary torsion step not sourced through the Cartan equation. It is not a physical spin-step wall stress. Phase III is therefore reclassified as an illustrative kinematic arbitrary-torsion example only, not a spin-fluid wall solution.

## Files and reproduce

- `scripts/self_consistent_wall.py`
- `tests/test_self_consistent_wall.py`
- `validation/SELF_CONSISTENT_PLANAR_WALL.json`
- `validation/pytest_self_consistent_wall.log`

```text
python -B -X utf8 research/v24_frontier_phase_IV/scripts/self_consistent_wall.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v24_frontier_phase_IV/tests
```

## Limits

Planar kinematic test only; signature `(-,+,+,+)` delta Einstein with U-05a `(+---)` torsion components reinterpreted—full covariant sign translation not done. No surface spin-stress elimination term added separately; no nonlinear horizon/interior matching. Phase IV remains an incremental hardening result, not a complete junction solution.
