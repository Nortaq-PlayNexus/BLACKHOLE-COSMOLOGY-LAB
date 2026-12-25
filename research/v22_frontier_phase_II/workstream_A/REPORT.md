# Workstream A — Complete fundamental spin-fluid action

**Classification/verdict:** **NO-GO for tested candidate classes; OPEN for a complete theory.** No candidate passes all A1–A15 consistency tests.

## Candidate screening

| Candidate | Kinetic/derivative spin term | Generates spin transport? | Limits | Verdict |
| --- | --- | --- | --- | --- |
| A1 algebraic spin density `L=α/2 S^{μν}u^λK_{μνλ}+L_fluid(n,s)+constraints` | none | **NO** — variation `∂L/∂S^{12}=αK_{120}/2+λ` has no time derivative | algebraic Weyssenhoff-like stress only | **NO-GO** as fundamental action |
| A2 Dirac + EC-Holst (U-05a/U-05d) | first-order spinor kinetic term | **YES** for Dirac field | Dirac, torsion-free, GR limits established at linear/flat level | valid fundamental action for Dirac, but spin current is totally antisymmetric; not the Weyssenhoff `u^λS^{μν}` current without coarse-graining |
| A3 derivative spin-density toy `L=-1/4 H_{λμν}H^{λμν}-...` | second-order in S | second-order wave | torsion-free wave, not BHL | **NO-GO** for Weyssenhoff/BHL: adds propagating spin DOF and wrong first-order transport |

## Detailed findings

1. **A1/A2/A3 variables and covariance.** The algebraic spin-density variable must be paired with a unit timelike fluid 4-velocity `u^μ`, number density `n`, entropy and spin magnitude/invariant. Frenkel `S^{μν}u_ν=0` removes three of six spin components but does not supply dynamics.
2. **Frenkel implementation.** A multiplier `λ_μ S^{μν}u_ν` enforces Frenkel; with only algebraic coupling to K, variation of S produces algebraic equations, and the Dirac-Bergmann toy (Workstream B) shows the conjugate momentum `p_S=0` and secondary constraint are second-class, eliminating S rather than evolving it.
3. **Weyssenhoff vs Dirac current.** In the rest frame `J_Weys^{μνλ}=S^{μν}u^λ` has only λ=0 entries and its total antisymmetrization norm is `1/√3≈0.577` of its norm (`verify_phase_ii.py`), whereas the Dirac spin current `(1/4)barψ{γ^ρ,σ^{μν}}ψ` is totally antisymmetric. They cannot be identified without an ensemble/coarse-graining map and additional terms.
4. **Coupling to tetrad/connection and Holst β.** U-05a established algebraic torsion elimination for a specified Weyssenhoff spin-contortion coupling with universal `θ(β)=β²/(1+β²)` and `A(β)` invertible for finite nonzero β. This is a conditional action-level coupling, not a complete fluid action.
5. **Field equations/Noether identities.** For A1 no spin transport equation and no complete Noether stress/spin conservation follow; for A2 free Dirac Belinfante bridge is verified (U-05d), but interacting curved-spacetime Noether identity and fluid limit are open.
6. **Limits.** Spinless/dust/torsion-free limits of A1 reduce to a perfect fluid + algebraic spin term, but fail A15 transport. A2 has Dirac and torsion-free limits. A3 has wave/torsion-free limit but wrong BHL/fluid limit.

## Checklist A1–A15

A1 variables: identified requirements only (OPEN). A2 covariant spin-density representation: algebraic tensor representation specified (CONDITIONALLY ESTABLISHED). A3 Frenkel multiplier: established algebraically (PROVEN in toy). A4 independent spin DOF/conjugates: no independent conjugate pair in A1; A3 adds extra DOF (NO-GO); OPEN. A5 derivative/kinetic: none in A1 (NO-GO); A2 first-order spinor; A3 second-order wave (NO-GO). A6 tetrad/connection/torsion coupling: explicit in A2/U-05a; fluid A1 only phenomenological. A7 Holst β: U-05a conditional result. A8 independent variations: A1 variation computed; A2 known; no complete fluid variation. A9 canonical stress/spin currents: free Dirac U-05d; fluid incomplete. A10 metric/connection field eqs: A2/U-05a; fluid incomplete. A11 conservation/Noether: open for fluid; free Dirac partial. A12 Belinfante: free Dirac PROVEN; curved/interacting open. A13 Dirac limit: A2 passes. A14 Weyssenhoff limit: not achieved by any candidate. A15 dust/spinless/torsion-free: trivial algebraic limits only.

**Outstanding assumptions:** choice of spin-current normalization/ensemble average, explicit derivative spinor/spin-potential kinetic term, construction of a coarse-grained Weyssenhoff fluid from a fundamental action, curved-space renormalization/Noether completion.
