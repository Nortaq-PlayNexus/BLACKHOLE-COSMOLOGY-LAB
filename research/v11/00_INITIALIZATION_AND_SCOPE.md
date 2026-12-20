# Phase 11 — initialization and scope

## 1. Starting state

```text
repository:     BLACKHOLE-COSMOLOGY-LAB
starting branch: research/full-retrospective-audit-v10
starting HEAD:   c1bfbac
new branch:      research/v11-weyssenhoff-principal-symbol
starting Zenodo: record 25367373, version 7.0.0 (Phase 10)
```

The Phase 10 record is the published retrospective audit. Phase 11 continues its strongest open lead: whether the full Weyssenhoff derivative spin stress changes the acoustic principal symbol.

## 2. Working-tree state

The tracked working tree at the start is clean at `c1bfbac`. `research/zenodo/`
contains untracked local publication material; it is not modified by Phase 11.
All Phase 11 work is under `research/v11/`.

## 3. Research question

> Under the declared ideal, zero-mean, isotropic Weyssenhoff ensemble, does the derivative spin stress alter the acoustic characteristic speeds of the reduced matter model?

Subquestions:

1. What is the linearized derivative spin stress in a local inertial frame?
2. Does the spin-transport equation couple spin perturbations to velocity gradients when the background spin is zero?
3. Does the spin sector factorize from the acoustic determinant?
4. Which assumptions are essential? What happens when they fail?
5. Does this strengthen, weaken, or leave unchanged the Phase 9 causal bound?

## 4. Scope

Phase 11 is a principal-symbol and closure audit. It is:

* a linearized tensor-structure analysis;
* a symbolic determinant factorization;
* a conditional closure statement;
* a set of negative controls for the assumptions.

It is not:

* a new collapse solver;
* a numerical spacetime evolution;
* a derivation of the full Weyssenhoff action;
* a proof that the ensemble assumptions are valid;
* a proof of a bounce or a baby universe.

## 5. Method

1. Start from the BHL Weyssenhoff stress decomposition and spin transport equation as recorded in the Phase 6/7 registers.
2. Linearize about a homogeneous unpolarized background in a local inertial frame.
3. Keep the derivative spin current, the spin transport, and the quadratic Cartan scalar.
4. Assemble the principal matrices including the spin perturbation.
5. Prove the block determinant factorization.
6. Test the factorization and its failure modes symbolically.
7. Compare the acoustic block with the Phase 9 result.

## 6. Preservation

Phase 11 does not modify any historical report, production file, or Zenodo file. The final validation checks the Phase 8, 9 and 10 manifests and the Zenodo receipt, and records an empty tracked diff outside `research/v11/`.

## 7. Success criterion

A conditional result is acceptable if its assumptions and failure modes are explicit. A negative result is acceptable. A claim that the full Weyssenhoff theory is solved would not be acceptable without the missing tensor closure.
