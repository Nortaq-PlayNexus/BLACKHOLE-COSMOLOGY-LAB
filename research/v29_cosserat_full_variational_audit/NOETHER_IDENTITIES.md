# Canonical currents and Noether identities (C21)

## 1. Conventions and scope

Signature `(+---)`, flat torsion-free formulas first, then the covariant RC/diffeo statement in variational form. The matter action is the reference completion of `VARIATIONAL_DERIVATION.md`. `T_can^{μν}` denotes the canonical (translation) energy–momentum tensor, and spin current conventions follow the v19/v26 Workstream-A signs:
```text
∂_ρ S^{ρμν} = -(T_can^{μν} - T_can^{νμ})       (on-shell flat-space Lorentz identity)
T_B^{μν} := T_can^{μν} + (1/2) ∂_ρ S^{ρμν}      (Belinfante–Rosenfeld tensor)
```
For a totally antisymmetric `S^{ρμν}` the double divergence `∂_μ∂_ρ S^{ρμν}` vanishes identically; for a general spin current it need not.

## 2. Canonical energy–momentum tensor

For a flat-space matter Lagrangian `L(φ^A,∂φ^A)` with no explicit `x`-dependence and constraints eliminated/on-shell, the translation Noether current is
```text
T_can^μ{}_ν = ∑_A π_A^μ ∂_ν φ^A - δ^μ_ν L ,       π_A^μ = ∂L/∂(∂_μ φ^A) .
```
For the spin-triad sector in flat spacetime the derivative part of `L` is
```text
L_kin = (1/2) S^{ij} e_{iρ} u^ν ∂_ν e_j^ρ ,
```
so (before imposing the connection/Cartan equation)
```text
π_{e_j^ρ}{}^ν = (1/2) S^{ij} e_{iρ} u^ν .
```
For the reference fluid completion, `π_φ^μ = J^μ` from `J^μ∂_μφ`, and the multipliers have no derivatives. Therefore
```text
T_can^{μν} = (1/2) S^{ij} e_{iρ} u^μ ∂^ν e_j^ρ + J^μ ∂^ν φ - η^{μν} L
```
(on the flat constraint surface; `L` includes `-ρ(n)+...-H_spin` and the multiplier/connection terms evaluated on constraints). This is not symmetric in general. In curved spacetime the canonical expression generalizes to a density, but the metric/Hilbert stress is not identical without the Belinfante/contact completion.

## 3. Spin current and its relation to torsion

From the independent-connection variation in C17, the algebraic torsion source is
```text
δ_Γ S_m = ∫ d^4x √-g [ β_src Σ^{μν}u^λ δK_{μλν} + ... ],
β_src = α + 1/2 ,
```
with additional terms from any independent Lorentz current if present. In the canonical non-double-counted choice (`α=0`, `β_src=1/2`) this is exactly the U-05a Weyssenhoff spin source. The associated spin-current tensor in the Weyssenhoff channel is proportional to
```text
J_W^{μνλ} = Σ^{μν} u^λ ,       Σ^{μν}=e_i^μ e_j^ν S^{ij} ,
```
which satisfies `Σ^{μν}u_ν=0` (Frenkel) and is antisymmetric in `μν`, but **not** totally antisymmetric in all three indices. Its totally antisymmetric projection has norm ratio `1/√3` (`weyssenhoff_dirac_limits.py`, ratio `0.577350269...`). This is the origin of the difference from the totally antisymmetric Dirac spin current `S_D^{ρμν}`.

For general local Lorentz rotations, the flat-space Noether identity is the algebraic relation
```text
T_can^{μν} - T_can^{νμ} = -∂_ρ S^{ρμν} ,
```
where `S^{ρμν}` is the local-Lorentz Noether spin current. The numerical algebraic check in `scripts/noether_currents.py` verifies the consequence for smooth trigonometric tensor fields:
- if the identity holds, `T_B=T_can+(1/2)∂S` is symmetric (`max asymmetry < 1e-12`);
- for a Dirac-type totally antisymmetric `S`, `∂_μ∂_ρS^{ρμν}=0` (`max norm 1.07e-16`);
- for a Weyssenhoff-type `S^{ρμν}∝Σ^{μν}u^ρ`, the double divergence is generically nonzero (`max norm 0.635` in the test sample).

Thus symmetry of `T_B` does not by itself guarantee conservation of `T_B` for the non-totally-antisymmetric Weyssenhoff current: the extra double-divergence torque must be canceled by the spin/contact equations (or included as an additional EC torsion-contact term). A full proof that the candidate equations supply that cancellation is **not** established in this audit; it is part of the open curved/contact completion.

## 4. Local Lorentz Noether identity

For the total action (gravity + matter) invariant under local Lorentz transformations of the frame/connection, the infinitesimal variation with local parameter `θ^{ab}(x)` vanishes identically after using the gravitational and matter field equations. In flat-space torsion-free assessment this reduces to the Workstream-A form
```text
T_can^{μν} - T_can^{νμ} = -∂_ρ S^{ρμν} .
```
In the presence of independent torsion/connection the covariant version contains the RC covariant divergence of the spin current and torsion-contact terms; schematic covariant form (to be verified in a full nonlinear closure):
```text
∇^{LC}_ρ S^{ρμν} + (T_can^{μν}-T_can^{νμ}) + torsion-contact = 0 .
```
The torsion-contact term is not fixed by the flat-space algebraic check and is **OPEN** for the candidate. No claim is made that the free Dirac identity verifies it for Weyssenhoff matter.

## 5. Diffeomorphism Noether identity

The exact variational content of diffeomorphism invariance is: for every compactly supported vector field `ξ^μ`,
```text
0 = δ_ξ S_m = ∫√-g [ (δS_m/δg_{μν}) ℒ_ξ g_{μν}
                     + (δS_m/δΓ^λ{}_{μν}) ℒ_ξ Γ^λ{}_{μν}
                     + (δS_m/δφ^A) ℒ_ξ φ^A ] ,
```
where on-shell the matter Euler–Lagrange variations vanish and the remaining identity relates the metric stress and connection/hypermomentum to the divergence of the canonical stress. In the flat torsion-free limit this reduces to
```text
∂_μ T_can^{μν} = 0  (on-shell) .
```
For the curved RC candidate, the explicit expanded identity in terms of `T_can` and the hypermomentum `Δ_λ{}^{μν}=2/√-g δS_m/δΓ^λ{}_{μν}` is not independently derived/verified here; only the exact variational identity and its flat limit are claimed. The curved identity and its compatibility with the Einstein–Cartan–Holst metric equation remain **OPEN/CONDITIONAL**.

## 6. Particle-number conservation

Variation of the reference fluid completion with respect to `φ` gives
```text
∇_μ J^μ = 0 ,       J^μ = n u^μ ,
```
and the `μ_μ` multiplier enforces `J^μ=nu^μ`. The `n` variation gives `μ·u = -ρ'(n)-∂_nH_spin`. The FLRW check `n∝a^-3`, `θ=3H`, gives residual `0.0` (`validation/NOETHER_CURRENTS.json`). This conservation is a property of the chosen fluid completion (`J^μ∂_μφ`), not of the minimal v28 writing alone.

## 7. Compatibility with Workstream A

Workstream A's corrected interacting Dirac result (`research/v26_u05d_interacting_counterexample/CORRECTION.md`, ERR-04/ERR-13) reports:
- full interacting EOM residuals `~1e-15`;
- flat-space on-shell Belinfante residual `R^{μν}=∂_ρS^{ρμν}+(T_can^{μν}-T_can^{νμ})` max norm `3.97e-14` for `λ=0,0.1,1.0`;
- the quartic term contributes only symmetric `-η^{μν}L_int` and no spin current.

The v29 check reads that validated JSON and records the compatibility result (`validation/NOETHER_CURRENTS.json`). Compatibility is at the level of the flat-space Dirac identity and the algebraic Belinfante structure. It does **not** establish:
1. the curved-spacetime Hilbert-stress equivalence for Dirac matter;
2. a Belinfante theorem for the Weyssenhoff/Cosserat current (non-totally-antisymmetric);
3. the curved RC diffeomorphism identity or contact terms for the candidate.

## 8. C21 verdict and limitations

| Item | Status |
| --- | --- |
| Flat-space canonical stress expression for spin-triad + reference fluid | DERIVED (formal, on-shell constraint surface) |
| Flat-space Belinfante algebra `T_B=T_can+1/2∂S` | SYMBOLICALLY/NUMERICALLY VERIFIED |
| Dirac-type totally antisymmetric double divergence zero | VERIFIED (`1.07e-16`) |
| Weyssenhoff-type double divergence nonzero | VERIFIED counterexample (`0.635`); conservation requires spin/contact EOM |
| Local Lorentz Noether identity (flat) | Verified algebraically; curved torsion-contact version OPEN |
| Diffeomorphism identity | Exact variational form; flat limit `∂_μT_can^{μν}=0`; curved RC expansion OPEN |
| Particle-number conservation | DERIVED/VERIFIED in reference fluid completion |
| Workstream A compatibility | Compatible on-shell flat-space Dirac result (`R≤3.97e-14`); curved/Weyssenhoff bridge OPEN |

Assumptions/limitations: flat-space torsion-free canonical derivations; reference fluid completion; no nonlinear curved solution; no curved-boundary boundary stress; no proof that the candidate's spin equation cancels the Weyssenhoff double-divergence term. Therefore C21 is **CONDITIONAL** (partial derivation + verified algebraic/flat identities), not PASS as a complete curved Noether theorem.

Evidence: `validation/NOETHER_CURRENTS.json`, `validation/INDEPENDENT_VALIDATION.json`, `research/v26_u05d_interacting_counterexample/validation/INTERACTING_BELINFANTE_COUNTEREXAMPLE.json`; script `scripts/noether_currents.py`.
