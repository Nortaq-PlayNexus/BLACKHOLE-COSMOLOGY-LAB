# Workstream B — Full nonlinear Einstein–Cartan constraint closure

**Classification/verdict:** **OPEN / BLOCKED by Workstream A.** Conditional reduction established; full nonlinear constraint algebra NOT computed or proven.

## Constraint register

| Sector | Candidate A1 algebraic fluid | Candidate A2 Dirac+Holst | Status |
| --- | --- | --- | --- |
| Canonical variables | fluid `(q,p)`, spin `S^{μν}` with no `\dot S` | tetrad/metric + spinor first-order variables + torsion algebraic | A1 toy; A2 partial |
| Spin/torsion momenta | `p_S=0` primary; secondary `S=J/k`; second-class pair | torsion has no independent momentum when `A(β)` invertible | A1 toy PROVEN; A2 conditional |
| Primary constraints | `p_S=0` | Dirac first-order spinor constraints + gauge constraints not fully classified | OPEN |
| Secondary constraints | `-J+kS=0` (toy) | not computed | toy proven |
| Hamiltonian/momentum | ADM GR + fluid constraints formal | harmonic/linearized constraint propagation only (U-07a) | OPEN nonlinear |
| Local Lorentz | not derived for fluid | Dirac spin current conservation required; flat bridge only | OPEN |
| Torsion constraints | solved algebraically | `T=A(β)^-1 b`; invertible β≠0 | CONDITIONALLY ESTABLISHED |
| β behavior | N/A | `A(β)` singular limits β=0/∞ need care; finite β invertible in U-05a trials | OPEN |

## Dirac–Bergmann toy calculation
For `L=1/2 m qdot² - V(q) + 1/2 k S² - J S`, the conjugate momentum `p_S=0`; the Hamiltonian is
`H=p²/(2m)+V - 1/2 kS² + JS`. Consistency `dot p_S=-∂H/∂S=kS-J=0` gives `S=J/k`; the Poisson bracket `{p_S,S-J/k}=-1` (computed magnitude 1) gives a second-class pair removed from the physical phase space. No independent spin DOF remains. Symbolic output in `independent_verification/PHASE_II_VERIFICATION_RESULTS.json`.

## Nonlinear closure conditions (not yet proven)
1. A diffeomorphism-invariant complete matter action with symmetric conserved Belinfante stress `∇_μT^{μν}=0`.
2. Invertible torsion-elimination operator `A(β)` on full nonlinear fields (no zero/kinetic degeneracy).
3. Boundary Nieh–Yan counterterm or boundary data (U-05c).
4. Local Lorentz/spin constraints preserved by evolution.

No actual nonlinear Poisson-bracket algebra, first/second-class full classification, nonlinear gauge-fixed evolution, β-dependent constraint transitions, or nonlinear DOF count was completed. B1–B16 remain OPEN except the toy constraint result and conditional torsion-elimination statement. GR/Dirac nonlinear closure is not claimed from linearized U-07a.
