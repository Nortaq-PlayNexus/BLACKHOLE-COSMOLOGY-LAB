# Phase V hardening workspace

Additive workspace on integration branch `research/integration-2026-12-25` (post Phase IV). It records the executed hardening check and explicitly lists what remains open.

## Executed check — U-05d free-field Belinfante identity is on-shell only

`hardening_checks.py` computes `R^{μν}=∂ρS^{ρμν}+(T_can^{μν}−T_can^{νμ})` for generic off-shell Dirac jets. It is nonzero (three random trials), while the free plane-wave solution satisfies `R=0` (U-05d). Therefore the free-field identity cannot be assumed to extend to the interacting quartic Holst theory without an explicit interacting Noether proof and possible interaction-dependent improvement term. U-05d interacting extension remains OPEN (ERR-04).

## Still open (not completed in this pass)

- explicit interacting quartic Belinfante/Noether derivation (ERR-04);
- symbolic proof of U-06a contortion cancellation and boosted covariance;
- genuine first-order material-tetrad/Cosserat spin-fluid action and A1–A15 gate tests;
- nonlinear EC constraint brackets and DOF count;
- action-derived non-ideal transport and perturbation theory;
- full inhomogeneous bounce, horizon and junction solution.

## Files / reproduce

- `scripts/hardening_checks.py`
- `tests/test_hardening.py`
- `validation/HARDENING_RESULTS.json`
- `validation/pytest_hardening.log`

```text
python -B -X utf8 research/v25_hardening/scripts/hardening_checks.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v25_hardening/tests
```
