# Workstream C — Complete non-ideal spin transport

**Classification/verdict:** **CONDITIONALLY ESTABLISHED minimal causal model; full theory OPEN and NOT derived from Workstream A action.**

## Model

Use the Frenkel transverse projector `h_{μν}=η_{μν}-u_μu_ν`,
`P^{μν}_{αβ}=1/2(h^μ_αh^ν_β-h^μ_βh^ν_α)`.
It is idempotent, symmetric on antisymmetric tensors and removes the `u`-longitudinal components (numerical residual `<1e-12`). U-06a established that the ideal Weyssenhoff RC→LC contortion correction cancels in the rest frame for algebraic torsion.

For a linearized transverse spin component `s(t,x)` with relaxation time `τ` and spin diffusivity `D`, the Maxwell–Cattaneo/Israel–Stewart-type telegraph equation is

```text
τ ∂_t² s + ∂_t s - D ∂_x² s = 0.
```

Fourier modes `s~exp(ikx-iωt)` satisfy

```text
τ ω² + iω - D k² = 0,
ω = [-i ± sqrt(-1+4τDk²)]/(2τ).
```

Properties:
- **Hyperbolicity:** requires `D/τ > 0`; high-k phase speed `c_*(D/τ)=sqrt(D/τ)`.
- **Causality:** `c_*≤1` in c=1 units, i.e. `D≤τ`.
- **Stability/damping:** for `D>0, τ>0` the damping rate is `1/(2τ)>0`; sample `τ=1,D=0.6,k=2` gives `ω=±1.4663-0.5i` (both decaying).
- **Relaxation limit `D=0`:** `s''+s'/τ=0` in time; homogeneous solution approaches a constant plus `e^{-t/τ}`; with FLRW lower-index volume scaling the spin density carries the extra `a^{-1}` factor from U-06a.
- **Entropy:** a minimal relaxation entropy production `σ_s=S²/(2Tτ)≥0` is positive for τ,T>0; a full second-order entropy current with gradient/viscous terms is not constructed.

## Independent vs derived coefficients

| Coefficient | Status |
| --- | --- |
| relaxation time `τ` | independent phenomenological parameter (not derived) |
| spin diffusivity `D` | independent; causal bound `D≤τ` |
| spin shear/rotational viscosities `η_s, ζ_s` | independent, not fixed |
| thermal-spin coupling `κ_T` | independent, not fixed |
| equation of state / spin chemical potential | not derived from A action |
| beta dependence | only through background θ(β) if action-level torsion coupling fixed; non-ideal coefficients assumed β-independent pending derivation |

## Limitations
The equation is linearized around flat space/homogeneous FLRW, not a complete nonlinear covariant Israel–Stewart system; no coupling to curvature/contortion beyond U-06a, no full entropy current inequality with all viscous terms, no kinetic/action derivation, and no nonlinear hyperbolicity/symmetrizer proof. C1–C15: C1/C2/C3 partial from U-06a; C4 conditional; C5–C10 minimal model only; C11–C13 linear telegraph analysis; C14 partial; C15 NOT_DERIVED.
