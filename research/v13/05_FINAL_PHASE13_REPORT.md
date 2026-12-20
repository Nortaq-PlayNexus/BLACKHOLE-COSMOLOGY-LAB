# Phase 13 — final scientific report

## 1. Decision

### **C — THE RESULT DEPENDS ON FORMULATION, CONSTRAINT TREATMENT OR CLOSURE**

The zero-speed Jordan block found in Phase 12 is not intrinsic from matrix data alone. In controlled reductions it can be removed by a valid constraint, a gauge quotient, or a projection, and it can also be retained on a different quotient. The fully constrained physical Einstein–Cartan–Weyssenhoff system cannot be decided from the available equations.

## 2. Established mathematical results

* The unconstrained zero-speed toy has algebraic multiplicity 3, geometric multiplicity 2, and a 2x2 Jordan block.
* Removing the spin mode or the coupled acoustic mode can diagonalize it.
* A gauge quotient can remove the same Jordan block.
* Naive constraint substitution can change the spectrum; constraints must be propagated.
* A constraint projection can remove the defect.
* The wave control is strongly hyperbolic with symmetrizer `I`.
* The defective control admits no positive-definite symmetrizer.
* Anisotropic covariance produces a direction-dependent background scalar and is incompatible with a single FLRW scale factor.
* The Frenkel condition leaves three spatial spin components.
* A seeded 100-case covariance sweep passes the PSD condition.

## 3. Conditional results

* Under ideal transport, covariance modes are zero-speed and do not change the nonzero acoustic polynomial.
* Isotropic finite variance is already encoded in `q(n_f)`.
* The Jordan block can be classified as gauge or physical only after a constraint algebra is supplied.
* Strong hyperbolicity may hold in one formulation and fail in another.

## 4. Failed or blocked tests

* Full constrained principal symbol: **BLOCKED** by the missing spin-current principal part, gauge-fixed EC system and junction.
* Strong hyperbolicity of the physical system: **NOT ESTABLISHED**.
* Direction-dependent speed analysis on a self-consistent anisotropic background: **BLOCKED**.
* Non-ideal transport: **BLOCKED** by missing constitutive coefficients.

## 5. Unresolved questions

1. Is the zero-speed chain physical after the full constraint reduction?
2. Does a positive-definite symmetrizer exist for the constrained system?
3. Is the system strongly hyperbolic in any admissible gauge?
4. Does anisotropic covariance produce a well-posed directional problem?
5. Which spin-current action and boundary conditions are physically selected?

## 6. What has not been claimed

No black-hole solution, cosmological bounce, baby universe, singularity avoidance or observational prediction is established. No regular causal bounce follows from this work.

## 7. Validation

The Phase 13 standalone audit passes **16 checks** and imports no historical research implementation. Historical suites remain unmodified. Details are in the validation artifacts and the experiment register.

## 8. Next necessary research

1. Specify a complete spin-current action and gauge-fixed Einstein–Cartan evolution system.
2. Derive the full principal matrix and constraint algebra.
3. Compute the physical quotient and Jordan structure.
4. Test for a symmetrizer and constraint propagation in at least two gauges.
5. Only then decide strong hyperbolicity.

## 9. Final statement

> Phase 13 shows that the Phase 12 Jordan block is a formulation-dependent feature of the zero-speed sector, not yet a demonstrated physical obstruction. Constraints and gauge quotients can remove it, but naive reductions can also change the spectrum. The full constrained Einstein–Cartan–Weyssenhoff system remains insufficiently specified, so strong hyperbolicity is neither established nor refuted. Decision C is the honest outcome.
