# Workstream D — Full inhomogeneous Einstein–Cartan bounce

**Classification/verdict:** **OPEN / conditional NO-GO for effective spin-fluid class.** No full inhomogeneous EC bounce solution constructed; full action-derived perturbations blocked by A/B.

## D1–D2 reproduced baseline
Homogeneous M1–M4 bounce model `q=αn²`, `n∝a⁻³`, `ρ∝a⁻⁴`, Holst `θ(β)=β²/(1+β²)` and `a_b(β)=sqrt(θ)a_b(∞)` (U-05b). Scalar perturbations in conformal Newtonian gauge with adiabatic barotropic closure give

```text
c_s²(x) = (2x²-9)/[3(2x²-3)],  x=a/a_b,  u=q/ρ=1/x².
```

At `x=1`, `c_s²=7/3>1`; pole at `x=√(3/2)` (`u=2/3`); `c_s²<0` on `√(3/2)<x<√(9/2)`; zero at `√(9/2)`; healthy `0<c_s²<1/3` only at `x>√(9/2)`. WKB amplification across the unstable band `G≈2.38240544807 k a_b`.

## D3–D11 revised perturbation theory and stability
- **Background:** D1 reproduced; D3 revised background from a complete Workstream A action cannot be derived because no action passes A.
- **Scalar:** gradient instability for high k; `c_s²` pole makes the mode equation singular; superluminality at bounce. A ghost-free quadratic action cannot be established because the kinetic coefficient near the pole requires the full action-level degrees of freedom.
- **Vector:** for a perfect fluid with zero vorticity/no anisotropic stress, no propagating vector wave; vector modes are constrained/decaying. No independent vector ghost found in the effective model.
- **Tensor:** `h_ij''+2Hcal h_ij'+k²h_ij=0`, characteristic roots `ω=±k`, speed 1; no ghost in the effective model.
- **Holst β:** dimensionless pathologies are unchanged by β; β rescales `a_b`, so high-k modes (`k a_b≫1`) remain unstable for every finite θ>0.

## D12–D16 nonlinear/numerical progress
No nonlinear inhomogeneous initial-value solver, spherical evolution, nonspherical evolution, convergence study or constraint-preservation test was completed. This is a deliberate blocker: without a complete action and nonlinear constraint closure, a numerical solution would not be a controlled EC prediction.

## Conditional no-go lemma
If a smooth inhomogeneous EC solution has a smooth homogeneous limit described by this effective spin-fluid closure with no extra spin/entropy/anisotropic principal-sector degrees, then arbitrary short-wavelength scalar perturbations are unbounded/ill-posed across the bounce. Hence no stable smooth inhomogeneous bounce of this restricted class exists. This is **not** a universal EC theorem; alternative fundamental actions/non-adiabatic closures may change the scalar principal symbol.

Bounce checklist: regularity FAIL (c_s² pole/superluminal), matter evolution conditional, constraint preservation NOT TESTED, hyperbolicity FAIL for scalar high-k modes, physical speeds FAIL, ghost freedom NOT ESTABLISHED, convergence NOT PERFORMED, boundary conditions NOT DEFINED. Viable bounce: **NO** in tested class.
