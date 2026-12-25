# Frontier Programme Phase I — five open establishments

Additive workspace on branch `research/v21-frontier-programme-2026-12-25` (from published v14 candidate commit `cf0624e`). It does not modify any published archive or earlier workspace.

**Honest status: none of the five full programmes is complete.** This Phase I records the rigorous obstructions, conditional reductions and minimal models established so far, so that later work starts from explicit gates rather than overclaiming.

| Frontier | Phase-I status |
| --- | --- |
| Complete fundamental spin-fluid action | **OPEN / obstruction (U-F1):** an action built only algebraically from spin density cannot generate spin transport; the Dirac fundamental spin current is totally antisymmetric, unlike the Weyssenhoff `u^λ S^{μν}` current. A derivative spinor/spin-potential term plus coarse-graining map is required. |
| Full nonlinear Einstein–Cartan constraint closure | **OPEN / conditional reduction (U-F2):** algebraic torsion eliminates auxiliary variables; full nonlinear constraint closure requires a diffeomorphism-invariant matter action with conserved symmetric Belinfante stress and non-degenerate torsion operator. Only free Dirac bridge is explicit; nonlinear proof missing. |
| Complete non-ideal spin transport | **OPEN / minimal model (U-F3):** transverse Frenkel projector is idempotent; relaxation model `D_u S + H... = -(S-S_eq)/τ` gives `S_ij∝e^{-t/τ}/a`, positive entropy production; causal Israel–Stewart coefficients, diffusion/viscosity/thermal-spin coupling and action derivation missing. |
| Full inhomogeneous Einstein–Cartan bounce solution | **OPEN / conditional no-go (U-F4):** the effective spin-fluid bounce has superluminal `c_s²=7/3`, singular pole at `x=√(3/2)` and gradient-instability band to `√(9/2)`; high-k scalar modes are ill-posed, so no stable smooth inhomogeneous bounce exists in this class without new closure. |
| Full horizon and junction-condition behaviour | **OPEN / distributional obstruction (U-F5):** a delta spin surface layer gives delta torsion and undefined `δ(z)²` in `K·K`; finite-jump Riemann–Cartan junction conditions need full RC extrinsic curvature and surface stress/spin; smooth spinless vacuum horizons remain GR-like locally. |

## Files

| File | Purpose |
| --- | --- |
| `REPORT.md` | Detailed five-part obstruction/status analysis |
| `scripts/frontier_programme_checks.py` | Symbolic/numeric checks for F1, F3, F4, F5 and status matrix |
| `tests/test_frontier_programme.py` | Regression tests |
| `validation/FRONTIER_PROGRAMME_RESULTS.json` | Machine-readable results |
| `validation/pytest_frontier.log` | Test log |
| `requirements_manifest.json` | Declared dependencies |

## Reproduce

```text
python -B -X utf8 research/v21_frontier_programme_2026-12-25/scripts/frontier_programme_checks.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v21_frontier_programme_2026-12-25/tests
```

No complete fundamental spin-fluid action, full nonlinear EC closure, complete non-ideal spin transport, full inhomogeneous bounce solution or horizon/junction solution is claimed. The checks validate the Phase-I obstruction/conditional statements only.
