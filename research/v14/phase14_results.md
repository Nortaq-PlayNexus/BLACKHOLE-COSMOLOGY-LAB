# Phase 14 results

## Scientific decision

### **UNRESOLVED**

Essential equations and physical closure remain unavailable for the complete Einstein–Cartan–Weyssenhoff principal-symbol analysis.

This is not a NO-GO for Einstein–Cartan theory and not a GO for a bounce.

## Established

**FACT**

* The project uses `(+---)`, `kappa=8*pi*G/c^4` and the minimal ECSK action with matter Lagrangian.
* The Cartan equation is algebraic in torsion for the minimal action.
* The Weyssenhoff and Dirac spin-fluid branches have different coefficients and pressure signs.
* The Frenkel condition leaves three independent spatial spin components in the rest frame.
* The reduced matter acoustic polynomial is `lambda*[-W*lambda^2+w*(1+w)*rho-2*q]`.

**DERIVATION**

* Torsion elimination gives a quadratic spin correction to the metric source.
* For the selected branch, `q=kappa*(hbar*c)^2*n_f^2/32`.
* At zero background spin, the ideal spin-transport principal part is advective.

## Conditional

**CONDITIONAL RESULT**

* The scalar spin and covariance transport identities hold under common flow, commuting average, isotropic second moment, ideal transport and no boundary source.
* The reduced causal bound `q<=w*(1+w)*rho/2` is exact for the reduced matter block.
* The Phase 13 Jordan block is formulation-dependent in controlled reductions; it is not classified as physical.

## Unresolved

* The complete spin-current principal part from an action.
- The gauge-fixed Einstein–Cartan evolution system.
- Constraint propagation equations and the physical constraint quotient.
- The full characteristic polynomial, eigenvector completeness and symmetrizer.
- Riemann–Cartan junction and boundary spin data.
- Whether any admissible formulation is strongly hyperbolic.

## Why work stopped at this boundary

The task requires the complete constrained principal symbol. The repository does not contain the spin-current principal equations or a gauge-fixed EC evolution system. Continuing would require inventing those equations, which the project rules forbid.

The defensible next step is to derive the spin-current principal part from a specified variational spin-fluid action (for example the Obukhov–Korotky formulation) and then assemble the gauge-fixed system. That is a research programme, not a single symbolic check.

## Next highest-value derivation

1. Specify one spin-fluid action and its spin current.
2. Derive the full stress and spin equations without ensemble averaging.
3. Linearize in a local orthonormal frame with a general background spin.
4. Assemble the principal matrix including the gravitational constraints and a chosen gauge.
5. Compute the characteristic polynomial and test for a symmetrizer.
6. Only then revisit the Jordan block.

No solver should be built before steps 1–5.
