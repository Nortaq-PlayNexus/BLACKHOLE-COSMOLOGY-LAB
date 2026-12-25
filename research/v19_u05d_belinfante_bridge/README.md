# U-05d — Canonical-to-Belinfante bridge for the Dirac field in EC+Holst

Additive workspace on branch `research/v19-u05d-belinfante-bridge-2026-12-25` (from v18 commit `d87df9f`). No published archive or earlier workspace is modified.

## Main result

For the Dirac field in signature `(+---)`:

```text
T_can^{μν} = (i/2)(barψ γ^μ ∂^νψ - (∂^ν barψ)γ^μψ) - η^{μν} L
S^{ρ μ ν}  = (1/4) barψ {γ^ρ, σ^{μν}} ψ,   σ^{μν}=(i/2)[γ^μ,γ^ν]  (totally antisymmetric)
∂_ρ S^{ρ μ ν} = -(T_can^{μν} - T_can^{νμ})
T_B^{μν} = T_can^{μν} + (1/2) ∂_ρ S^{ρ μ ν}
          = (i/4) barψ [γ^μ ↔∂^ν + γ^ν ↔∂^μ]ψ - η^{μν}L
```

`T_B` is symmetric and conserved on-shell; it matches the standard symmetric Dirac Belinfante tensor. The identity `∂S = -antisym(T_can)` and symmetry/conservation are verified to `~1e-15` on a superposition of free massive plane waves at generic points. The spin current is totally antisymmetric (verified symbolically and numerically).

For the torsion-eliminated Holst action, the additional quartic axial-current term is

```text
L_quartic = (3/16) κ θ(β) J_5^μ J_{5μ},   θ(β)=β²/(1+β²).
```

It has derivative order 0, contributes only `-η^{μν}L_quartic` (symmetric) to canonical stress and **zero** to the spin current. Therefore it does not change the Belinfante improvement operator; `β/θ` enters only the symmetric interaction coefficient. The canonical-to-symmetric bridge is independent of the Barbero–Immirzi parameter.

## Files

| File | Purpose |
| --- | --- |
| `REPORT.md` | Derivation, verification, limits |
| `scripts/verify_belinfante_bridge.py` | Symbolic gamma algebra, plane-wave superposition canonical/Belinfante check, conservation and Holst-quartic analysis |
| `tests/test_belinfante_bridge.py` | Regression tests |
| `validation/BELINFANTE_RESULTS.json` | Machine-readable results |
| `validation/pytest_belinfante.log` | Test log |
| `requirements_manifest.json` | Declared dependencies |

## Reproduce

```text
python -B -X utf8 research/v19_u05d_belinfante_bridge/scripts/verify_belinfante_bridge.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v19_u05d_belinfante_bridge/tests
```

## Limits

Explicit verification is the free Dirac field in flat spacetime; the quartic Holst interaction is treated by derivative counting/Noether structure, not a full interacting curved-spacetime calculation. Curved-spacetime Hilbert/metric stress variation, spin-connection/tetrad terms, boundary terms and full interacting Noether identity remain open. U-05 remains PARTIAL/NOT_RESOLVED overall.
