# Phase 11 — Weyssenhoff derivative-spin principal-symbol audit

## 1. Starting point

Phase 11 continues from the Phase 10 retrospective record:

```text
Zenodo record: 25367373 (version 7.0.0, Phase 10)
local HEAD:    c1bfbac
branch:        research/v11-weyssenhoff-principal-symbol
```

## 2. Decision

### **CONDITIONAL**

Under the declared ideal, zero-mean, isotropic Weyssenhoff ensemble, the derivative spin stress does **not** add an acoustic mode. The spin sector is advective at leading order, and the acoustic principal determinant remains the Phase 9 determinant.

This is not a proof that the full Weyssenhoff theory has been solved. It is a conditional invariance lemma: nonzero background polarization, spin-variance anisotropy, nonideal transport, boundary spin, or a noncommuting average can change the symbol.

## 3. Main result

At linear order in a zero-background-spin ensemble:

* the averaged derivative spin stress vanishes because `<S>=0` and the average commutes with the derivative;
* the unaveraged derivative spin stress is a pure mixed heat-flux contribution, not a radial pressure perturbation;
* the ideal spin-transport principal part is advection; its velocity-coupling RHS is proportional to the background spin and vanishes when that background is zero;
* a spin column with `M_t=I`, `M_x=0` factorizes out of the principal determinant, so its coupling to other equations does not change the acoustic roots.

For the selected source, the acoustic determinant is still

```text
lambda*[-W*lambda^2+w*(1+w)*rho-2*q],
W=(1+w)*rho-2*q.
```

Phase 9's reduced bound `q<=w(1+w)rho/2` therefore remains the mean-field bound. Phase 11 neither strengthens it into a full EC theorem nor removes it.

## 4. What fails

The invariance lemma fails if:

* the background spin is nonzero;
* the spin perturbation has a velocity time-derivative coupling;
* the second moment is not isotropic;
* the average does not commute with the derivative;
* the transport is not ideal;
* boundary spin flux is present.

The audit records the first two as explicit negative controls.

## 5. Layout

| File | Content |
|---|---|
| [00_INITIALIZATION_AND_SCOPE](00_INITIALIZATION_AND_SCOPE.md) | Starting state and scope |
| [01_SOURCE_CONVENTIONS_AND_WEYSSENHOFF_STRESS](01_SOURCE_CONVENTIONS_AND_WEYSSENHOFF_STRESS.md) | Source tensor and conventions |
| [02_LINEARIZED_ENSEMBLE_AND_SPIN_TRANSPORT](02_LINEARIZED_ENSEMBLE_AND_SPIN_TRANSPORT.md) | Linearization and advection |
| [03_PRINCIPAL_SYMBOL_FACTORIZATION](03_PRINCIPAL_SYMBOL_FACTORIZATION.md) | Block determinant lemma |
| [04_NEGATIVE_CONTROLS_AND_SCOPE_LIMITS](04_NEGATIVE_CONTROLS_AND_SCOPE_LIMITS.md) | Essential assumptions |
| [05_RELATION_TO_PHASE9_CAUSAL_BOUND](05_RELATION_TO_PHASE9_CAUSAL_BOUND.md) | Effect on the Phase 9 bound |
| [06_FINAL_SCIENTIFIC_DECISION](06_FINAL_SCIENTIFIC_DECISION.md) | Final decision |
| [07_LIMITATIONS_AND_NEXT_STEPS](07_LIMITATIONS_AND_NEXT_STEPS.md) | Remaining work |

## 6. Reproduction

```text
python research/v11/verification/independent_phase11_audit.py --output research/v11/artifacts/independent_phase11_audit.json
python research/v11/validation/run_phase11_validation.py --output-dir research/v11/artifacts
python -m pytest research/v11/tests -q
```

## 7. Plain-English summary

The extra "spin gradient" terms could have changed how waves travel through the spinning matter. Under the project's assumptions, they do not: the average spin gradient is zero, and the remaining spin disturbance is just carried along with the fluid instead of creating a new wave. So the earlier `2/9` versus `1/2` problem is not fixed by those terms. It is also not made worse. If the matter is polarized, or the averaging assumptions fail, the conclusion can change; those cases are still open.
