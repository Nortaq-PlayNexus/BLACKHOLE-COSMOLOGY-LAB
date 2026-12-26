# Workstream C screening — material-tetrad/Cosserat spin-fluid candidate

Branch `research/v28-cosserat-action-screening` (from integration `dfebe4d`). This is a **screening/candidate construction**, not a passed C1–C12 action.

## Candidate variables and action (flat-space first, then RC covariant promotion)

- Fluid: particle density `n`, unit timelike 4-velocity `u^μ` (`u²=1`).
- Material spatial triad `e_i^μ` (`i=1..3`), orthogonal to `u`, orthonormal `e_i·e_j=δ_ij`; this implements Frenkel automatically (`S^{μν}=e_i^μ e_j^ν S^{ij}`, `S^{μν}u_ν=0`).
- Antisymmetric spin density `S^{ij}` (conjugate to material-frame rotation).
- Material frame angular velocity `ω_{ij} = e_{iμ} u^ν ∇^{RC}_ν e_j^μ` (antisymmetric).
- Candidate phase-space action:
  `S = ∫√-g [ L_fluid(n) + (1/2) S^{ij} ω_{ij} - H_spin(S^{ij}, n) + L_Σ + L_grav ]`,
  where `L_Σ = α S^{ij} u^λ K_{...}` is the Weyssenhoff/torsion coupling and `L_grav` includes tetrad and independent Lorentz connection with Holst β; `H_spin` is an unspecified constitutive spin energy.

## Screening result

- **Genuine first-order structure:** because `L` is linear in `ω = D_u e`, variation with respect to `S^{ij}` gives the constitutive relation `ω_{ij}=∂H_spin/∂S^{ij}`, while variation with respect to the material triad yields a first-order Euler/transport equation for `S^{ij}`. Unlike algebraic A1, spin transport is not absent.
- **Frenkel:** automatic by triad construction (`S^{μν}u_ν=0`).
- **Torsion/Holst:** RC derivative in `ω` and `L_Σ` couples torsion/contortion; β enters via algebraic torsion elimination as in U-05a.
- **Dirac/Weyssenhoff limit:** not established; `H_spin(S,n)` and the coarse-graining map must be derived. Different choices of `H_spin` give different transport laws, so the action is not yet predictive.
- **Canonical/Noether:** no complete stress/spin current or constraint analysis yet.

## Gate status

C1 OPEN; C2 CONDITIONALLY ESTABLISHED (first-order kinetic structure); C3 PASS by triad/Frenkel construction; C4–C7 OPEN; C8–C9 OPEN; C10–C11 OPEN; C12 OPEN (alternative Cosserat actions not yet compared).

**Verdict:** candidate survives the algebraic-action no-transport obstruction but fails to be a complete fundamental action until `H_spin`, microphysical completion, torsion coupling and constraint closure are derived. No full Weyssenhoff limit or bend/constraint claim is made.
