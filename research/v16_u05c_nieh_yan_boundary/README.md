# U-05c — Nieh–Yan boundary decomposition of the Holst term

This additive workspace completes the local action-level analysis of U-05a on branch `research/v16-u05c-nieh-yan-boundary-2026-12-25` (from v15 commit `03b4965`). It does not modify any published archive or earlier workspace.

## Main result

On a flat background with coordinate-dependent torsion, in the conventions of U-05a (`ε^{0123}=+1`):

```text
ε^{abcd} R_{abcd}(Γ) = -(1/2) ε^{abcd} T^e{}_{ac} T_{ebd} - ∂_c S^c,
S^c = ε^{cabd} T_{abd}.
```

Hence the Holst density decomposes as

```text
(1/(2β)) ε^{abcd} R_{abcd}(Γ)
  = (1/(2β)) QT - (1/(2β)) ∂_c S^c,
QT = -(1/2) ε^{abcd} T^e{}_{ac} T_{ebd}.
```

- The **bulk quadratic term** is the one that produces the U-05a `θ(β)=β²/(1+β²)` suppression.
- The **surface term** is `-(1/(2β κ16)) ∮ S^c dΣ_c` on a region with boundary.
- On a closed manifold or with periodic/rapid-falloff torsion, the surface term vanishes and the U-05a/U-05b bulk results are unchanged.
- With free torsion variations on a boundary, stationarity requires `δS^c|∂M=0` or the compensating counterterm `+(1/(2βκ16))∮ S^c dΣ_c`. As `β→0`, the boundary coefficient diverges and the boundary prescription becomes essential, while the bulk `θ→0` suppression remains.

## Verification

`scripts/verify_nieh_yan_boundary.py` constructs a generic degree-2 polynomial 24-component torsion field with symbolic derivatives, evaluates the curvature and identity at three generic points, checks the constant-torsion reduction of U-05a, and checks the β-decomposition for `β=0.25,1,2,-1,10`. All residuals are below `1e-13`.

```text
python -B -X utf8 research/v16_u05c_nieh_yan_boundary/scripts/verify_nieh_yan_boundary.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v16_u05c_nieh_yan_boundary/tests
```

## Files

| File | Purpose |
| --- | --- |
| `REPORT.md` | Derivation, boundary analysis and limitations |
| `scripts/verify_nieh_yan_boundary.py` | Symbolic-polynomial/component verification |
| `tests/test_nieh_yan_boundary.py` | Regression tests |
| `validation/NIEH_YAN_RESULTS.json` | Machine-readable results |
| `validation/pytest_nieh_yan.log` | Test log |
| `requirements_manifest.json` | Declared dependencies |

## Limits

The component verification uses a flat background with coordinate-dependent torsion; global curved-boundary and densitized epsilon terms require the standard exterior-form treatment and are stated rather than independently simulated on a curved 4-manifold. No black-hole entropy, torsion-charge, junction-condition or quantum-gravity claim is made. U-05 remains PARTIAL/NOT_RESOLVED overall; U-05c addresses the local Nieh–Yan/boundary decomposition.
