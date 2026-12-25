# U-07a — Principal symbol and constraint propagation for an explicit Dirac + EC-Holst system

This additive workspace continues U-05/U-07 on branch `research/v17-u07a-principal-symbol-2026-12-25` (from v16 commit `9827d6a`). It does not modify any published archive or earlier workspace.

## Results

### 1. Torsion has no propagating mode in algebraic EC + Holst

The 24-component torsion equation after variation is a 24x24 algebraic linear system `A(β) T = source(ψ)`. `A(β)` is independent of `ω` and `k` and has full rank 24 for the tested `β = 0.25, 1, 2, -1, 10`. Torsion is therefore solved as a constraint `T = A(β)^-1 b(ψ)`, contributing **zero propagating torsion modes**.

### 2. Explicit Dirac + gravity principal symbol

For a massless minimally coupled Dirac field after torsion elimination, linearized about flat space in harmonic gauge:

- Dirac symbol `P(ω,k) = γ^0 ω - γ^i k_i`, with `P² = (ω² - |k|²) I₄` and `det P = (ω² - |k|²)²`. Characteristic roots are `ω = ±|k|`, each multiplicity 2.
- The 10 trace-reversed metric components in harmonic gauge have principal matrix `(ω² - |k|²) I₁₀`; determinant `(ω² - |k|²)^10`; speed 1.
- Harmonic constraints `C_μ = ∂^ν \bar h_{μν} = 0` propagate via `□C_μ = -2κ ∂^ν T_{μν}`; the massless Dirac plane-wave stress tensor is conserved (`k^ν T_{μν}=0`), so `□C_μ=0`.
- **The Holst/Immirzi parameter does not change this principal symbol.** It enters only through the algebraic torsion solution and the zero-derivative quartic current interaction, whose project-normalized coefficient is `(3/16) κ θ(β) J_μJ^μ`.

### 3. Reduced ideal spin-fluid acoustic block with Holst

Substituting `q = θ α n²` into the Phase 11/14C acoustic block gives

```text
det(B - λA) = λ [ -W λ² + w(1+w)ρ - 2q ],
W = (1+w)ρ - 2q,   q = θ α n²,
c_s² = [w(1+w)ρ - 2q] / W.
```

The factorization is independent of the derivative spin coupling `D` in the upper-right block; only the zero-speed Jordan structure can depend on `D` (Phase 11 result). This is a reduced mean-field block, not the full constrained EC symbol.

## Verification

`scripts/principal_symbol_u07a.py` uses SymPy for the 4x4 Dirac Clifford/determinant algebra, NumPy for a null plane-wave stress check, the 24x24 torsion operator from the U-05a convention for β values, and the symbolic acoustic determinant. All checks pass.

```text
python -B -X utf8 research/v17_u07a_principal_symbol/scripts/principal_symbol_u07a.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v17_u07a_principal_symbol/tests
```

## Limits

This is a **linearized flat-background Dirac+gravity principal-symbol analysis** plus a reduced acoustic block. It does not prove nonlinear full Einstein–Cartan strong hyperbolicity, derive the full nonlinear physical DOF quotient, analyse a massive/quartic-interacting background, or resolve the polarized spin-fluid zero-speed Jordan sector. U-07 remains PARTIAL/NOT_RESOLVED overall; U-07a resolves the explicit Dirac+Holst linearized principal-symbol and torsion-mode question under the stated scope.
