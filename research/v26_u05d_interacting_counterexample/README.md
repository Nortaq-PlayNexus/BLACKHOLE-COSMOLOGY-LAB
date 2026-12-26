# Phase VI — Corrected interacting quartic Belinfante/Noether check

**Correction notice:** the initial v26 numerical "counterexample" was traced to a sign error in the barψ Euler–Lagrange equation and is **retracted** (see `CORRECTION.md`; ERR-04/ERR-13). Git history preserves the failed version.

## Corrected result

For `L = L_Dirac + λ J5_μ J5^μ`, random complex spinors solve the full interacting Euler–Lagrange equations (EOM residuals `<1e-12`). With the unmodified flat-space spin current `S^{ρμν}` and canonical stress (including symmetric `−η^{μν}L_int`):

```text
R^{μν}=∂ρS^{ρμν}+(T_can^{μν}−T_can^{νμ}) ≈ 0   (≤ ~1e-14)
```

for `λ = 0, 0.1, 1.0`. The quartic term contributes zero direct spin current (no derivatives) and only symmetric `−η L_int` to canonical stress, so it does not alter the flat-space Belinfante antisymmetric part or require a new improvement term. The free-field flat-space bridge extends on-shell to the quartic interaction.

**Scope:** flat-space canonical/Belinfante construction verified numerically on random on-shell configurations; curved-spacetime Hilbert/metric stress and nonlinear constraints remain open. The Phase V off-shell fact remains valid: the identity is on-shell only.

## Files / reproduce

- `scripts/interacting_belinfante_counterexample.py`
- `tests/test_interacting_counterexample.py`
- `CORRECTION.md`
- `validation/INTERACTING_BELINFANTE_COUNTEREXAMPLE.json`

```text
python -B -X utf8 research/v26_u05d_interacting_counterexample/scripts/interacting_belinfante_counterexample.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v26_u05d_interacting_counterexample/tests
```
