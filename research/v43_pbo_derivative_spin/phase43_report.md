# Phase 43 report

## Exact Eq. (4.7) recovered visually

Source: Ponomarev, Barvinsky and Obukhov (2017), printed page 61, PDF page 72. The 600 dpi crop is `research/v43_pbo_derivative_spin/eq47_crop.png`.

```text
T^eff_mu_nu = p^eff g_mu_nu + (p^eff + epsilon^eff) u_mu u_nu
              + 2c (u^alpha u^beta - g^{alpha beta})
                 \overset{\{}{\nabla}_alpha (u_(mu S_nu)beta)

epsilon^eff = epsilon - kappa c^2 S^2
p^eff       = p - kappa c^2 S^2
```

The derivative is the Levi-Civita covariant derivative, indicated by the braces over `nabla` (the same notation used in the immediately preceding variation of the Christoffel symbols). The Phase 42 transcription omitted `kappa` from the spin correction; the page image shows `kappa c^2 S^2`.

## Derivative-spin term

```text
D_mu_nu := +2c (u^alpha u^beta - g^{alpha beta})
             \overset{\{}{\nabla}_alpha (u_(mu S_nu)beta)
         = -2c h^{alpha beta}
             \overset{\{}{\nabla}_alpha (u_(mu S_nu)beta)
```

It is a projected space-time derivative of the mixed spin–velocity object `u_(mu S_nu)beta`. It is not removed by Frenkel alone: Frenkel sets `S_mu_nu u^nu=0`, not the derivative of the projected spin.

## Normalization resolution (CONDITIONAL)

From the Phase 22–23 definitions:

```text
S_mu_nu = (1/2) sigma^ij b_i_mu b_j_nu
S^2 = (1/2) S_mu_nu S^mu_nu = sigma^2/4.
```

The project uses `q = kappa*s^2/4`. If the project's `s^2` is the specific spin squared `sigma^2`, then

```text
q = kappa*sigma^2/4 = kappa*S^2.
```

For `c=1`, this equals PBO's `kappa c^2 S^2`. The `1/4` is then a specific-spin to spin-density conversion, not an error. This identification is **conditional** on `s^2=sigma^2`; the source does not print the project variable.

## Homogeneous and isotropic reduction

For a homogeneous isotropic background, `S_mu_nu` and `u^mu` are spatially homogeneous, so the spatial projected derivative in `D_mu_nu` vanishes. The derivative term is therefore absent at the exact homogeneous background level, but survives in perturbations. It must not be dropped identically.

## Conservation status

The effective stress should satisfy the Bianchi identity if it comes from the complete action. The derivative term is the spin-divergence contribution required by angular-momentum conservation. An explicit divergence calculation using the PBO spin equation was not completed here. Conservation remains **CONDITIONAL**, not independently verified.

## Phase 15 dependency

The reduced acoustic polynomial uses the perfect-fluid part with `q`. If `q=kappa*sigma^2/4`, the polynomial is unchanged in form. The derivative-spin term vanishes at the homogeneous background but can change perturbation equations and the principal symbol. The Phase 15 result remains valid in its reduced homogeneous model; it is not thereby a complete ECSK prediction.

## Final classification

```text
SOURCE PAGE RECOVERY:              A - ESTABLISHED
EXACT EQUATION TRANSCRIPTION:      A - ESTABLISHED (visual)
DERIVATIVE-SPIN IDENTIFICATION:    B - ESTABLISHED UNDER EXPLICIT ASSUMPTIONS
FRENKEL CANCELLATION:              C - UNDERDETERMINED
TRANSPORT-DEPENDENT CANCELLATION:  C - UNDERDETERMINED
CONSERVATION:                     C - UNDERDETERMINED
HOMOGENEOUS REDUCTION:             B - ESTABLISHED UNDER EXPLICIT ASSUMPTIONS
SPIN NORMALIZATION:               B - CONDITIONAL on s^2=sigma^2
COSMOLOGICAL COEFFICIENT CONVERSION: B - CONDITIONAL
PHASE 15 COMPATIBILITY:           B for the reduced model; C for full ECSK
```

No **D** decision is awarded.

## Direct answers

1. Exact PBO Eq. (4.7): displayed above.
2. Complete derivative-spin term: `2c(u^alpha u^beta-g^{alpha beta})∇^{{}}_alpha(u_(mu S_nu)beta)`.
3. Contractions: `alpha,beta` in the projector; `beta` with the spin; `mu,nu` symmetrized.
4. Frenkel alone: no complete elimination.
5. Transport required for conservation: the spin field equation, in exact form not yet derived.
6. Homogeneous/isotropic cosmology: the derivative term vanishes at background order.
7. Does it modify density or pressure? It is a separate stress term, not part of `epsilon_eff` or `p_eff` as displayed.
8. PBO `S^2`: `(1/2)S_mu_nu S^mu_nu`.
9. Project `s^2` same quantity? Not proven; `s^2=sigma^2=4S^2` is the conditional identification.
10. `q=kappa*s^2/4` follows? Conditionally, if `s^2=sigma^2` and `c=1`.
11. Phase 15 survives: as a reduced homogeneous model; perturbation/principal-symbol claims do not.
12. Remains underdetermined: exact spin transport, derivative term cancellation, conservation, and the `s^2` identification.

## Publication

No commit, push, Zenodo upload or publication was performed.
