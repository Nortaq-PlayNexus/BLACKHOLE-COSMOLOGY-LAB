# Frontier Programme Phase I report

**Status:** additive research workspace on branch `research/v21-frontier-programme-2026-12-25` (from `cf0624e`).  
**Verdict:** **Phase-I obstructions and conditional reductions established; all five full establishment targets remain OPEN/NOT_COMPLETED.** No false completion claim is made.

## 1. Complete fundamental spin-fluid action (U-F1)

### Established obstruction
The Weyssenhoff ansatz for the spin current is

```text
J^{μνλ} = S^{μν} u^λ.
```

In the fluid rest frame `u^λ=(1,0,0,0)` and with spatial spin `S^{12}≠0`, this current has only a `0` component in the third slot; its total antisymmetrization is nonzero and it is **not** totally antisymmetric. The spin current of the explicit minimal Dirac action (U-05d) is

```text
S_Dirac^{ρμν} = (1/4) barψ {γ^ρ, σ^{μν}} ψ,
```

which **is** totally antisymmetric. Hence the known fundamental matter action cannot be directly identified with the Weyssenhoff fluid current without an ensemble/coarse-graining map (and additional terms).

Moreover, an action depending on a spin-density variable `S^{μν}` only algebraically,

```text
L_toy = (α/2) S^{12} K_{120} + λ S^{12} + L_fluid(n, ...),
```

gives an algebraic variation `∂L/∂S^{12} = α K_{120}/2 + λ`, with **no time derivative of S**. Such an action determines S algebraically but cannot generate a spin-transport equation; Frenkel and algebraic Cartan equations overconstrain or leave no independent spin evolution. A fundamental action must include either:
- a derivative spinor/spin-potential kinetic term (as in the Dirac action), or
- an independent conserved spin current with a Lagrange multiplier and a specified constitutive/thermodynamic closure.

**Remaining open:** construction of a complete local covariant action for a spin fluid (including entropy/number currents and spin kinetic/chemical-potential terms) whose variations yield Frenkel, BHL-type transport, stress-energy and a well-posed initial-value formulation, plus a systematic coarse-graining map from a microphysical field.

## 2. Full nonlinear Einstein–Cartan constraint closure (U-F2)

### Conditional reduction
The algebraic Cartan equation gives

```text
A(β) T = b(spin/current),   A(β)=-M_R + (1/(2β)) M_E,
```

with `A(β)` invertible for β≠0 (U-05a/07a). Thus torsion has no independent canonical momentum and is eliminated in favor of matter variables. The remaining nonlinear theory has Einstein–Hilbert metric dynamics with an effective matter sector.

The ADM Hamiltonian/momentum constraints close under hypersurface deformation if:

1. the matter action is diffeomorphism invariant and gives a symmetric conserved Belinfante stress `∇_μ T^{μν}=0`;
2. the torsion elimination operator remains invertible on the full nonlinear field space (no kinetic degeneracy);
3. boundary/surface spin terms are absent or consistently canceled by the Nieh–Yan counterterm (U-05c);
4. no additional independent torsion constraint survives.

U-05d established the canonical-to-Belinfante bridge only for the flat-space free Dirac field and argued by derivative counting that the Holst quartic term does not change it. For the Weyssenhoff fluid, U-F1 shows no complete fundamental action exists yet, so its nonlinear Noether identity and constraint closure cannot be established.

**Remaining open:** explicit nonlinear Hamiltonian constraint algebra for a complete EC matter action, nonlinear Belinfante/metric stress equivalence in curved spacetime, proof of constraint propagation and gauge-fixed strong hyperbolicity, and obstruction analysis for degenerate/non-invertible torsion regimes and boundaries.

## 3. Complete non-ideal spin transport (U-F3)

### Minimal established model
Let `h_{μν}=η_{μν}-u_μu_ν` be the transverse projector. On rest-frame antisymmetric spin, the transverse projector

```text
P^{μν}_{αβ} = 1/2 (h^μ_α h^ν_β - h^μ_β h^ν_α)
```

is idempotent, maps antisymmetric tensors to Frenkel-transverse antisymmetric tensors and annihilates `u_β`; numerical checks give residual `<1e-12`.

A minimal phenomenological relaxation extension in flat FLRW is

```text
D_u S_ij + H S_ij = -(S_ij - S_ij^eq)/τ.
```

For `S_eq=0`, the solution is

```text
S_ij(t) = C_ij exp(-t/τ)/a(t),
S^2 ∝ a^-6 exp(-2t/τ).
```

A candidate entropy production density `σ_s = S^2/(2Tτ) ≥ 0` is positive for `τ,T>0`, satisfying the simplest relaxation second-law bound.

**Remaining open:** a complete non-ideal spin-fluid theory with causal second-order (Israel–Stewart/Maxwell–Cattaneo) relaxation, spin diffusion, rotational/shear viscosities, thermal-spin coupling, spin-density and temperature evolution, positivity/causality constraints, entropy-current construction and derivation from an action or kinetic equation. The single-τ model above is illustrative, not complete.

## 4. Full inhomogeneous Einstein–Cartan bounce solution (U-F4)

### Conditional no-go for the effective spin-fluid class
From U-08a, linear scalar perturbations of the effective flat-radiation spin-fluid bounce have

```text
c_s^2(x) = (2x^2-9)/[3(2x^2-3)],   x=a/a_b,  u=q/ρ=1/x^2.
```

Consequences:

- at the bounce `x=1`: `c_s^2=7/3 > 1` (superluminal);
- at `x=√(3/2)` (`u=2/3`): `c_s^2` has a pole and the Newtonian potential equation is singular;
- on `√(3/2)<x<√(9/2)` (`2/9<u<2/3`): `c_s^2<0`, gradient instability with high-k growth rate `γ(k)≈|k|√(-c_s^2)`; WKB amplification `G≈2.3824 k a_b`;
- only for `x>√(9/2)` does `0<c_s^2<1/3` return.

**Lemma (conditional no-go):** If a smooth inhomogeneous EC solution has a smooth homogeneous limit described by this effective spin-fluid closure with no extra spin/entropy/anisotropic degrees that alter the principal scalar sector, then arbitrary short-wavelength scalar perturbations are unbounded/ill-posed across the bounce. Hence no stable smooth inhomogeneous bounce exists in this limited class.

**Remaining open:** full inhomogeneous EC initial data and evolution, non-adiabatic entropy/spin perturbations, anisotropic covariant closure, alternative fundamental actions that may change `c_s^2`, and numerical spacetime construction. This is not a universal no-go for every EC theory.

## 5. Full horizon and junction-condition behaviour (U-F5)

### Distributional obstruction
In algebraic EC, `T = A(β)^{-1} J_spin`. If a thin surface carries a delta-function spin density,

```text
S_surface ∝ δ(z),
```

then torsion/contortion contains `δ(z)`, and curvature contains quadratic products `K·K`, hence `δ(z)^2`, which is not a defined distribution. Regularizing `δ_ε(z)=ε/[π(z^2+ε^2)]` gives

```text
∫ δ_ε(z)^2 dz = 1/(2π ε) → ∞   as ε→0.
```

Thus a delta spin layer produces divergent wall stress unless a renormalization/regularization and surface counterterm prescription is supplied. Finite-jump (step) spin/torsion distributions avoid `δ²` and admit distributional curvature.

### Formal finite-jump conditions (to be completed)
For a hypersurface with unit normal `n^μ` and induced metric `h_{ab}`:

1. `[h_{ab}] = 0` (induced metric continuous);
2. finite jump `[K^{RC}_{ab}]` of the full Riemann–Cartan extrinsic curvature, with torsion-step contributions to the distributional Einstein tensor;
3. Israel-like jump relation equals the surface stress tensor;
4. Cartan equation relates torsion jumps to jumps of spin density, not to delta surface spin unless regularized.

In a spinless vacuum, algebraic torsion vanishes for finite β, so a smooth horizon in the exterior is locally torsion-free Schwarzschild/Kerr geometry. Torsion can appear inside spinning matter or in a regularized surface layer; a full nonlinear horizon/junction solution with spin flux and matching conditions remains open.

## 6. Summary matrix

| Target | Phase-I result | Complete? |
| --- | --- | --- |
| Fundamental spin-fluid action | Algebraic-action no-transport obstruction; Dirac vs Weyssenhoff current symmetry mismatch | **NO** |
| Full nonlinear EC constraint closure | Conditional reduction; explicit proof only free Dirac bridge | **NO** |
| Complete non-ideal spin transport | Projector + single-τ relaxation/entropy model | **NO** |
| Full inhomogeneous EC bounce | Conditional scalar no-go for effective spin-fluid class | **NO** |
| Full horizon/junction behaviour | Delta-spin δ² obstruction; formal finite-jump conditions | **NO** |

## 7. Verification

`scripts/frontier_programme_checks.py` performs symbolic/numeric checks for the obstruction/conditional statements (7 checks, PASS). It does not claim to solve the five open programmes.

```text
python -B -X utf8 research/v21_frontier_programme_2026-12-25/scripts/frontier_programme_checks.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v21_frontier_programme_2026-12-25/tests
```
