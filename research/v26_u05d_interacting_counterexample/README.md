# Phase VI — Explicit counterexample to the unmodified interacting Belinfante identity

Workspace on branch `research/v26-interacting-noether-counterexample` (from integration commit `f149c16`). It resolves the first hardening item: **free-field Belinfante identity is not automatically valid for the quartic Holst interaction**.

## Result

For `L = L_Dirac + λ J5_μ J5^μ`, random complex spinors are used to solve the full interacting Euler–Lagrange equations for the first derivatives `∂ψ` and `∂barψ` (linear least squares; EOM residuals `<1e-12`). With the unmodified free-field spin current and canonical stress:

- `λ=0`: residual `R^{μν}=∂ρS^{ρμν}+(T_can^{μν}−T_can^{νμ})` is zero (`0.0`).
- `λ=0.1`: `||R|| = 2.29, 2.87, 3.59`.
- `λ=1.0`: `||R|| = 80.38, 49.37, 82.68`.

Thus the unmodified free-field Belinfante bridge **fails on full interacting solutions**. An interaction-dependent improvement term or modified spin current is required; U-05d interacting extension remains OPEN (ERR-04).

## Files / reproduce

- `scripts/interacting_belinfante_counterexample.py`
- `tests/test_interacting_counterexample.py`
- `validation/INTERACTING_BELINFANTE_COUNTEREXAMPLE.json`
- `validation/pytest_interacting_counterexample.log`

```text
python -B -X utf8 research/v26_u05d_interacting_counterexample/scripts/interacting_belinfante_counterexample.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v26_u05d_interacting_counterexample/tests
```

## Limits

Numerical counterexample, not a closed-form improvement term; flat-space canonical stress/spin current only; does not rule out a corrected Belinfante/spin current, only the unmodified free-field bridge.
