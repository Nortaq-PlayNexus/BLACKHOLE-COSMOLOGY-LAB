# Phase 14C results

## Decision

### **UNRESOLVED**

The spin invariants share the same algebraic definition, but the tensor normalization relating BHL to the project is not established. The factor-of-four discrepancy is therefore proven to depend on an unverified identification, not proven to be an error.

## Gates

| Gate | Result | Reason |
|---|---|---|
| A: spin invariants and definitions reconciled? | **CONDITIONAL** | Both use `(1/2)S_ab S^ab`; density/per-particle normalization not proven equal |
| B: factor-of-four resolved or proven identification-dependent? | **UNRESOLVED** | It depends on `S_BHL=lambda*S_project`; agreement needs `lambda=1/2` |
| C: project random-spin coefficient independently derived? | **UNRESOLVED** | It follows from the Poplawski statistical average, not from OK/RS full texts |
| D: transport equation established for the selected model? | **CONDITIONAL** | Structural match with BHL Eq. (29); connection and variational order unresolved |
| E: averaging commutes with linearisation? | **CONDITIONAL** | First-order equality holds under a commuting average and zero mean |
| F: reproducible matter-sector principal symbol established? | **CONDITIONAL** | Zero-background-spin block only |
| G: bounce predictions recalculated under every defensible normalization? | **PASS for the scaling family** | Any `R>0` preserves the causal/threshold no-overlap; numerics scale as `sqrt(R)` |

## What is proven

- `s^2` and BHL `S^2` have identical algebraic definitions as quadratic contractions.
- If the spin tensors differ by `lambda`, the effective coefficients differ by `4*lambda^2`; agreement requires `lambda=1/2`.
- The project transport equation is structurally BHL Eq. (29).
- For any positive normalization factor `R`, the causal threshold remains below the acceleration threshold for `0<=w<1`.
- The flat bounce scale scales as `sqrt(R)`.
- The acceleration at the flat turn is normalization-independent.

## What remains conditional

- The value of `lambda`.
- The fermion number-density and spin-statistics conventions.
- The derivative convention in the transport equation.
- The ensemble isotropy assumptions.
- The nonzero-background spin principal symbol.

## Bounce implication

The existing bounce mechanism does not survive as a causal bounce. Its causal incompatibility is invariant under a positive rescaling of the spin correction. Its numerical location is not. A corrected normalization would move the bounce, not make it causal in this reduced model.
