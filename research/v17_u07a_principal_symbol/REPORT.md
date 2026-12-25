# U-07a report — principal symbol and constraints for an explicit Dirac + EC-Holst system

**Status:** additive research workspace on branch `research/v17-u07a-principal-symbol-2026-12-25` (from v16 commit `9827d6a`).  
**Decision:** **B — established at linearized principal-symbol/constraint level for the explicit Dirac + algebraic EC-Holst system; reduced acoustic block conditional.**  
**Programme status:** U-07 remains PARTIAL/NOT_RESOLVED overall; nonlinear full EC hyperbolicity and complete physical DOF quotient are not established.

## 1. Question and scope

Previous phases established only a reduced matter-sector acoustic symbol (Phase 11/14C) and algebraic H-sector rank matrices. They did not assemble a principal symbol for an explicit fundamental matter action with torsion eliminated, nor check constraint propagation.

U-07a selects the simplest explicit action available after U-05:

```text
massless minimally coupled Dirac field + Einstein-Cartan-Holst gravity,
with algebraic torsion eliminated exactly as in U-05a/U-05c,
linearized around flat space in harmonic gauge.
```

This is deliberately narrower than the full spin-fluid inhomogeneous system. It allows a concrete principal-symbol, torsion-mode and constraint-propagation test.

## 2. Torsion sector: no propagating torsion mode

For the quadratic gravitational Holst action of U-05a, the torsion field equation in a fixed metric background is the 24x24 algebraic system

```text
A(β) T = b(ψ),   A(β) = -M_R + (1/(2β)) M_E,
```

where `M_R` and `M_E` are the quadratic forms of `R(Γ)` and the Holst pseudoscalar on the 24 antisymmetric torsion components. `A(β)` contains no `∂_t` or `∂_i` and has rank 24 for every tested β (`0.25, 1, 2, -1, 10`), with condition numbers 1.4–4.0 in the U-05a trials.

Consequences:

- torsion is solved as `T = A(β)^-1 b(ψ)`; it is a constraint/determined variable, not an evolution variable;
- there are **zero propagating torsion modes** in this algebraic EC+Holst theory;
- the Holst parameter β changes the algebraic map and the lower-order effective coupling, not the number of torsion characteristic modes.

## 3. Explicit Dirac + metric principal symbol

### 3.1 Dirac block

In the Dirac representation with signature `(+---)`, symmetrized gamma matrices satisfy `{γ^μ,γ^ν}=2η^{μν}I`. For the massless principal symbol

```text
P(ω,k) = γ^0 ω - γ^i k_i,
```

the symbolic calculation gives

```text
P²(ω,k) = (ω² - |k|²) I₄,
det P(ω,k) = (ω² - |k|²)²,
```

so the characteristic roots are `ω = ±|k|`, each with algebraic multiplicity 2, and the Dirac principal speed is 1 (null cone). A direct numerical check at a random null momentum confirms rank 2, nullspace dimension 2, and a conserved massless plane-wave stress tensor `k^ν T_{μν}=0` (residual `~5e-16`).

### 3.2 Metric block and constraints

For the 10 trace-reversed metric perturbations in harmonic gauge around flat space, the linearized principal operator is

```text
P_metric(ω,k) = (ω² - |k|²) I₁₀,
det P_metric = (ω² - |k|²)^10.
```

The harmonic gauge conditions are

```text
C_μ = ∂^ν \bar h_{μν} = 0.
```

At linear order the Bianchi identity gives

```text
□ C_μ = -2κ ∂^ν T_{μν}.
```

For the massless Dirac plane wave, `∂^ν T_{μν}=0` on-shell, so `□C_μ=0`. Thus if `C_μ` and `∂_t C_μ` vanish initially, they remain zero: the harmonic constraints propagate at the linearized principal level. Residual gauge freedom remains; the standard linearized GR result has two physical tensor polarizations, but U-07a does not re-derive the full nonlinear constraint quotient.

### 3.3 The Holst parameter does not enter the principal symbol

The torsion-eliminated effective Dirac interaction from U-05a is

```text
L_quartic = (3/16) κ θ(β) J_μ J^μ,
θ(β)=β²/(1+β²),
```

where `J_μ` is the axial current. This term has **zero derivatives**; in the principal symbol it contributes only to lower order. Therefore:

- the characteristic matrix and speeds of the Dirac + metric sector are independent of β;
- β changes the algebraic torsion solution and the strength of the lower-order four-fermion coupling only;
- within this explicit system, the Immirzi parameter cannot change strong hyperbolicity or characteristic cones at principal-symbol level.

## 4. Reduced ideal spin-fluid acoustic block with Holst

For comparison with the project's effective homogeneous model, substitute `q=θ α n²` into the Phase 11/14C reduced acoustic block. With `W=(1+w)ρ-2q`:

```text
A = [[1, 0, 0],
     [-2θαn, 1, 0],
     [0, 0, W]]
B = [[0, 0, n],
     [0, 0, W],
     [-2θαn, w, 0]]
```

and SymPy gives

```text
det(B - λA) = λ [ -W λ² + w(1+w)ρ - 2q ],
c_s² = [w(1+w)ρ - 2q] / [(1+w)ρ - 2q].
```

The factorization holds for any θ; θ rescales the spin-correction contribution to the acoustic speed. This reproduces the Phase 11 zero-speed spin-sector factorization: a derivative spin coupling `D` in the upper-right block does not enter the determinant, although it may affect the geometric multiplicity/Jordan structure of the zero-speed sector. This is a reduced mean-field block, not the full constrained Einstein–Cartan symbol.

## 5. Checks performed (`validation/PRINCIPAL_SYMBOL_RESULTS.json`)

| Check | Result |
| --- | --- |
| Dirac Clifford algebra and `P²=(ω²-|k|²)I₄` | PASS |
| `det P = (ω²-|k|²)²` | PASS |
| Massless plane wave: null momentum, rank 2, nullity 2 | PASS |
| Massless plane-wave stress conservation | PASS (`~5e-16`) |
| 24x24 torsion operator rank 24 for β=0.25,1,2,-1,10 | PASS |
| Torsion operator independent of `ω`, `k`, no time derivative | PASS |
| Holst quartic coefficient `3κθ/16`, derivative order 0 | PASS |
| Acoustic block determinant factorization with θ | PASS |
| Summary | **PASS** |

## 6. Limitations and remaining U-07 questions

- Linearized flat-background Dirac+gravity system only; no nonlinear full EC well-posedness proof.
- The 10 harmonic-gauge metric components are not the physical quotient; the standard two graviton polarizations are stated, not derived as a nonlinear DOF count.
- Massive Dirac and interacting quartic background terms are lower order at the principal symbol; their dispersion/constraint effects are not analysed.
- The reduced spin-fluid acoustic block is a separate effective model; its derivative couplings, polarized background and zero-speed Jordan structure remain partially unresolved.
- Full constraint algebra, connection-sector boundary conditions and Riemann–Cartan junction conditions remain open (U-05c/U-06/U-08).
- No inhomogeneous collapse/bounce, black-hole interior or observational prediction is claimed.

## 7. Reproduce

```text
python -B -X utf8 research/v17_u07a_principal_symbol/scripts/principal_symbol_u07a.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v17_u07a_principal_symbol/tests
```
