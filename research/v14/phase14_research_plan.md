# Phase 14 research plan

## Starting state

```text
repository: C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB
starting branch: research/v13-constrained-principal-symbol
starting HEAD: b3700a3
phase 14 branch: research/v14-full-ec-principal-symbol
```

## Objective

Determine whether a fully specified, constrained, gauge-fixed Einstein–Cartan matter system admits a strongly hyperbolic evolution formulation. The central question is whether the complete physical system has real characteristic speeds, a complete eigenbasis and a bounded positive symmetrizer.

## Work breakdown

| Step | Output | Status rule |
|---|---|---|
| 1. Conventions and action | source-grounded inventory | must cite actual project source |
| 2. Field equations | metric, connection, Cartan, matter, spin, constraints | derived or cited |
| 3. Spin-current principal part | independent spin variables and their derivatives | blocked if no action-level closure |
| 4. Gauge-fixed reduction | variables, gauge, constraints, auxiliary fields | no invented gauge |
| 5. Principal symbol | explicit matrix and characteristic polynomial | symbolic verification required |
| 6. Constraint propagation | subsidiary system | independent test |
| 7. Strong hyperbolicity | eigenbasis, symmetrizer, uniform bounds | no real-eigenvalue shortcut |
| 8. Jordan reassessment | gauge/constraint/physical classification | quotient required |
| 9. Junction workstream | separate matching analysis | not a substitute for bulk symbol |
| 10. Literature comparison | equations, not titles | no novelty claim without it |

## Deliverable policy

The requested deliverable list is retained as the target structure. A deliverable is not marked complete unless its equations and verification exist. Missing closure inputs are recorded rather than filled with invented equations.

## Decision gates

```text
GO:          complete formulation and verified hyperbolicity over a stated domain
CONDITIONAL: restricted matter model, background, gauge or parameter domain
NO-GO:       demonstrated obstruction for a specified formulation
UNRESOLVED:  essential equations or physical closure remain unavailable
```

## Current gate

The starting state is **UNRESOLVED** for the full EC–Weyssenhoff system: the spin-current principal part, gauge-fixed evolution system, constraint propagation and junction are not established. Phase 13's controlled Jordan-block result is not a physical no-go.
