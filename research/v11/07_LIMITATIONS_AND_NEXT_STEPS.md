# Phase 11 — limitations and next steps

## 1. Limitations

* The analysis is linearized in the spin tensor and in the fluid perturbations.
* The background is homogeneous and unpolarized.
* The ensemble average is assumed to commute with the covariant derivative.
* The second spin moment is assumed isotropic.
* The spin transport is ideal; no collision, torque, diffusion or boundary term is included.
* The full tensor principal symbol is not assembled.
* The Levi-Civita acoustic block is the Phase 9 reduced block, not a full Einstein–Cartan symbol.
* No spacetime solution, horizon, junction or bounce is constructed.

## 2. What is now better understood

The derivative spin stress is not a hidden source of a new acoustic speed in the mean-field model. At linear order it is a heat flux, and its ensemble mean vanishes. The spin perturbation is advective when the background spin is zero. The acoustic bound is therefore robust to that particular sector.

The remaining problem is not "the derivative term was forgotten". It is whether the ensemble assumptions are correct, and what happens when they fail.

## 3. Recommended next research

### Priority 1 — polarized background

Derive the principal symbol for a nonzero background spin orientation. This is the first assumption whose failure changes the acoustic block.

### Priority 2 — noncommuting average

Specify a microphysical model in which `<D S> != D<S>` and compute the effective source. This likely requires a kinetic or path-integral treatment.

### Priority 3 — anisotropic second moment

Generalize the spin correlation tensor and determine whether axisymmetric variance generates radial/tangential stress differences at first order.

### Priority 4 — kinetic closure

Construct a spin kinetic equation with an explicit collision term and derive the mean stress and transport laws. This is the only route to a first-principles `q(n)`.

### Priority 5 — junction and boundary spin

Specify a Riemann–Cartan matching formalism and surface spin data before any interior–exterior claim.

### Priority 6 — full principal symbol

Assemble the coupled metric, fluid, spin and constraint sectors in a gauge-fixed formulation. This remains a mathematical task, not a solver task.

## 4. Recommended next phase

A **polarized-spin principal-symbol phase** is the most direct continuation. It should either derive a modified acoustic determinant or establish that the polarized corrections are lower order under a specified transport law.

A solver phase is still not recommended.

## 5. Status

```text
mean-field derivative stress:   factorized
polarized background:           open
anisotropic correlation:        open
kinetic closure:                blocked
full EC principal symbol:       blocked
regular bounce:                 not established
baby universe:                  no evidence
```

## 6. Closing assessment

Phase 11 removes one specific loophole and sharpens where the next one lies. It does not prove that a bounce is possible, and it does not prove that one is impossible in every spin-fluid theory. The honest position is a conditional invariance result plus a clear list of assumptions that could overturn it.
