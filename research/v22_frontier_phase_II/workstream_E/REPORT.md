# Workstream E — Horizons and junction conditions

**Classification/verdict:** **OPEN / PARTIAL.** Distributional obstruction PROVEN; generalized extrinsic-curvature non-symmetry identity PROVEN/NUMERICALLY VERIFIED; full nonlinear junction and horizon solution NOT achieved.

## E1–E10 geometry, matching and distributional curvature
Work in Gaussian normal coordinates near a hypersurface Σ (`z=0`), induced metric `h_{ab}` and unit normal `n^μ`. Full connection `Γ=Γ_LC+K`.

1. **Metric/tetrad matching:** induced metric `h_{ab}` must be continuous (`[h_{ab}]=0`); a discontinuous metric gives a distributional connection not in the standard junction class.
2. **Connection step:** if `Γ` has finite jump `[Γ^ρ_{μν}]`, curvature has a delta part
   `R^ρ{}_{σ μν}^{δ} = δ_Σ ( n_μ [Γ^ρ_{ν σ}] - n_ν [Γ^ρ_{μ σ}] )`.
3. **Generalized RC extrinsic curvature:**
   `K_{ab}=h_a{}^μ h_b{}^ν ∇^{RC}_μ n_ν`.
   It is **not symmetric** when torsion has tangential-tangential components. Since `∇_μn_ν-∇_νn_μ=-T^ρ_{μν}n_ρ`,
   `K_{[ab]} = -1/2 h_a{}^μh_b{}^ν T^ρ_{μν}n_ρ`.
   Numeric random check in `verify_phase_ii.py`: `||K_[ab]||≈3.24`, identity residual `6.1e-16`.
4. **Surface stress/spin:** the Einstein-tensor delta coefficient equals a surface stress tensor; Cartan equation `T=A(β)^{-1}J_spin` relates finite torsion jumps to finite spin-density jumps.
5. **Delta surface spin:** if `S_surface∝δ(z)`, then `T∝δ(z)`, `K∝δ(z)`, and curvature contains `K·K∝δ(z)²`, which is undefined. Gaussian regularization `δ_ε=ε/[π(z²+ε²)]` gives `∫δ_ε²dz=1/(2πε)→∞` (numeric rows in verification JSON). A finite wall stress requires renormalization/counterterm; the result is regularization-dependent.

## E11–E16 horizons and limits
- **Spinless vacuum:** with zero spin current, algebraic Cartan gives `T=0` (for finite nonzero β), so an exterior vacuum region is locally torsion-free Schwarzschild/Kerr; a smooth event horizon has standard GR-like local regularity unless a surface layer is present.
- **Apparent/event horizons:** no nonlinear apparent-horizon or event-horizon solution with interior spinning matter was constructed; no cosmological matching or black-hole interior/exterior solution.
- **GR/spinless limits:** formal torsion-free limit recovers Einstein–Israel junction conditions `[K_{ab}]-h_{ab}[K]` (with the standard orientation/sign) when contortion jumps vanish; this was not solved for a full spherical horizon.
- **Uniqueness/regularization:** junction conditions with finite jumps are formally expressible, but uniqueness, regularization independence and compatibility with nonlinear constraints are NOT established.

## Formal conditions (conditional, not complete)
`[h_{ab}]=0`; finite `[Γ]`/`[K_{ab}]`; distributional Einstein equation with surface stress; finite spin jump from Cartan; no unregularized δ spin layer. Full nonlinear Riemann–Cartan initial-boundary/horizon matching remains OPEN.
