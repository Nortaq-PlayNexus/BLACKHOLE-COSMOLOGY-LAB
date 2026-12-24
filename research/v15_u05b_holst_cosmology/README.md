# U-05b — Cosmological scaling under Holst suppression of torsion

This additive workspace continues the U-05a result of `research/v14_u05_holst_torsion_elimination/`:

```text
q(beta) = theta(beta) * q_min,    theta(beta) = beta^2 / (1 + beta^2)
alpha(beta) = theta(beta) * alpha0
```

on branch `research/v15-u05b-holst-cosmology-2026-12-25` (from v14 commit `561a71e`). It does not modify any published archive, candidate, historical phase or earlier workspace.

## Results

- **Spin-fluid M1–M4:** `a_b(beta) = sqrt(theta) a_b(infinity)`, `rho_b(beta) = theta^-2 rho_b(infinity)`, `a_ddot(beta) = theta^-3/2 a_ddot(infinity)`, curvature invariants scale as `theta^-2` (quadratic invariants as `theta^-4`); bounce condition holds and NEC/SEC/WEC/DEC violation pattern is unchanged for every `theta > 0`.
- **Bounce time:** closed form `t_b = sqrt(3/kappa) a_b^2 F(1/a_b)`, `F(X)=1/2[X sqrt(X^2-1) + arcosh X]`; `t_b` varies modestly from the minimal-EC value to the flat-radiation big-bang time `0.5 sqrt(3/kappa)` as `theta -> 0`, while `a_b -> 0`.
- **Dirac branch:** `T_cr(beta) = T_cr(infinity)/sqrt(theta)`, `a_cr(beta) = sqrt(theta) a_cr(infinity)`, `v(beta) = v(infinity)/sqrt(theta)`, `T_cr a_cr / A = sqrt(e)` invariant, `p_eff/rho_eff = 3` invariant, NEC/SEC/WEC hold and DEC fails; the bounce remains a cusp with distributional curvature and tends to the singular big-bang limit as `theta -> 0`.
- **Baseline cross-check:** setting `theta = 1` reproduces the v12.1 M1–M4 values and the v12.2 Dirac example to better than `1e-10`.

## Files

| File | Purpose |
| --- | --- |
| `REPORT.md` | Formulas, tables, interpretation and limitations |
| `scripts/holst_cosmology_scaling.py` | Symbolic and numerical verification, closed-form quadrature and JSON output |
| `tests/test_holst_cosmology.py` | 30 regression/verification tests |
| `validation/HOLST_COSMOLOGY_RESULTS.json` | Machine-readable results |
| `validation/pytest_holst_cosmology.log` | Test log |
| `requirements_manifest.json` | Declared runtime/test dependencies |

## Reproduce

```text
python -B -X utf8 research/v15_u05b_holst_cosmology/scripts/holst_cosmology_scaling.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v15_u05b_holst_cosmology/tests
```

All models remain effective homogeneous truncations/source-model closures; no full torsionful PDE, regular smooth bounce, inhomogeneous or black-hole-interior claim is made. Not peer-reviewed.
