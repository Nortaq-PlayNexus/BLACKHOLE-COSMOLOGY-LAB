# Phase III — Planar Riemann–Cartan junction example

Additive workspace on branch `research/v23-frontier-phase-III` (from Phase II commit `667c83f`). It continues Workstream E with an explicit finite-jump planar wall calculation.

## Result

In Gaussian normal coordinates near `z=0` with metric `ds²=-f(z)dt²+dx²+dy²+dz²` (signature `(-,+,+,+)`), a finite jump of the full connection `Γ=Γ_LC+K` produces distributional curvature

```text
R^ρ_{σ μν}^{δ} = δ(z) ( n_μ [Γ^ρ_{ν σ}] - n_ν [Γ^ρ_{μ σ}] ),   n_μ=δ_μ^z.
```

- **Torsion-free wall** (`Δf' = 1`): `G^δ_mixed = diag(1, 1/2, 1/2, 0)`; all normal components vanish. This gives the planar surface-stress pattern.
- **Additional torsion step** `ΔT^z_{xy}=0.7` (finite step, no delta spin layer): contortion jump is computed from the torsion jump; the torsion contribution to `G^δ_mixed` is purely tangential and antisymmetric,
  `ΔG^δ_x{}^y = -0.35`, `ΔG^δ_y{}^x = +0.35`, with all normal components still zero.
- Thus a finite torsion step changes the tangential surface stress; an antisymmetric part appears, indicating that surface stress/spin matching must use the full non-symmetric Riemann–Cartan junction structure.
- An actual delta spin layer would give delta torsion and **undefined `δ²` curvature**, as established in Phase II; it is not assigned a finite junction value here.

## Formal finite-jump conditions (scope-limited)

1. `[h_{ab}]=0` induced metric continuous.
2. Finite `[Γ^ρ_{μν}]` and finite generalized extrinsic curvature `K_{ab}=h_a^μh_b^ν∇_μ n_ν`.
3. `G^δ_{ab}` defines surface stress; normal-normal and normal-tangential components must vanish for an isolated wall with no normal flux.
4. Cartan equation gives finite `[T]=A(β)^-1[spin]` jumps; no unregularized delta spin layer.

## Files and reproduce

- `scripts/planar_rc_junction.py`
- `tests/test_planar_rc_junction.py`
- `validation/PLANAR_RC_JUNCTION_RESULTS.json`
- `validation/pytest_planar_rc_junction.log`

```text
python -B -X utf8 research/v23_frontier_phase_III/scripts/planar_rc_junction.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v23_frontier_phase_III/tests
```

**Limits:** planar static wall in normal coordinates, signature `(-,+,+,+)` differs from bulk `(+---)`, surface stress inferred from delta Einstein tensor, no nonlinear constraint compatibility, no spherical/black-hole horizon or event-horizon matching, uniqueness/regularization dependence of surface spin layers remains open. E/U-08 remain partial/open.
