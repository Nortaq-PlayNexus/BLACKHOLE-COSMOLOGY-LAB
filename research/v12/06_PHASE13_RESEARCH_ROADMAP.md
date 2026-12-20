# Phase 12 — Phase 13 research roadmap

Phase 13 is chosen after the Phase 12 result: the nonzero acoustic polynomial is unchanged in the ideal local block, but strong hyperbolicity is not established. The highest-value next question is therefore the zero-speed and anisotropic-background structure, not another parameter scan.

## 1. Branch A (recommended) — strong hyperbolicity of the zero-speed sector

Question:

> Is the coupled spin/acoustic zero-speed sector diagonalizable, or does it contain a physical Jordan block?

Work:

1. Assemble the full principal matrix including the constraint sector.
2. Compute the minimal polynomial and Jordan chains at `lambda=0`.
3. Determine whether the spin coupling `D` annihilates the acoustic null vector.
4. Check whether the Frenkel constraint removes the problematic spin modes.
5. Test a symmetrizer or a positive-definite energy functional.
6. Classify weak versus strong hyperbolicity.

Outcome:

* if diagonalizable, Phase 11's factorization can be promoted;
* if not, the reduced model is weakly but not strongly hyperbolic, and a different closure or gauge is required.

## 2. Branch B — anisotropic background

Triggered by the confirmed anisotropic stress.

Question:

> What are the characteristic speeds on a self-consistent anisotropic (Bianchi/LTB) background with a traceless spin covariance?

Work:

1. Choose a Bianchi type compatible with the covariance principal axes.
2. Derive the constraint and evolution equations.
3. Compute the full principal symbol.
4. Determine direction-dependent speeds and eigenvector completeness.
5. Check energy conditions and stability.
6. Compare with the FLRW limit.

This is a much larger problem than the local FLRW block. It should not be attempted by simply adding an anisotropic pressure to the FLRW equations.

## 3. Branch C — non-ideal transport closure

Triggered by the structural counterexamples.

Question:

> Which causal constitutive theory for spin relaxation/diffusion preserves hyperbolicity?

Work:

1. Select a published spin-hydrodynamic or Israel–Stewart-type closure.
2. Derive the relaxation and diffusion coefficients.
3. Check causality and stability.
4. Compute the principal symbol.
5. Do not invent coefficients.

If no defensible closure exists, record that and stop.

## 4. Branch D — polarized background

Triggered by the Phase 11 negative control.

Question:

> What polarised Weyssenhoff configuration is dynamically consistent, and how does it change the acoustic determinant?

Work:

1. Specify the background spin orientation and magnitude.
2. Solve the background equations.
3. Linearize the spin and acoustic sectors together.
4. Identify the coupling terms.
5. Determine whether the factorization survives in any parameter range.

## 5. Branch E — full Einstein–Cartan collapse

This remains premature. It requires:

* a closed matter model;
* a gauge-fixed evolution system;
* constraint propagation;
* center and boundary data;
* a Riemann–Cartan junction;
* a verified hyperbolic domain;
* a justified solver.

None is available.

## 6. Priority order

```text
1. Branch A: strong hyperbolicity / Jordan structure
2. Branch B: anisotropic background if A is well posed
3. Branch C: non-ideal closure if literature supports it
4. Branch D: polarized background as a controlled extension
5. Branch E: collapse solver only after 1-4
```

## 7. Success criteria

A useful Phase 13 result may be positive or negative:

* positive: a diagonalizable zero-speed sector and a well-posed reduced system;
* negative: a physical Jordan block or a proof that the reduced closure cannot be strongly hyperbolic;
* either way, no bounce or baby-universe claim unless the full equations and evidence support it.
