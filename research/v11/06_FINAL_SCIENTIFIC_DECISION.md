# Phase 11 — final scientific decision

## 1. Decision

### **CONDITIONAL**

The derivative spin stress of the ideal, zero-mean, isotropic Weyssenhoff ensemble does not add an acoustic mode. The Phase 9 acoustic determinant and its causal bound are unchanged within that ensemble.

This is not a full Weyssenhoff solution. It is a conditional principal-symbol invariance result with explicit failure modes.

## 2. Evidence summary

| Finding | Classification |
|---|---|
| Mean derivative spin stress vanishes under `<S>=0` and commuting average | CONFIRMED |
| Linear derivative stress is a mixed heat-flux term, not radial pressure | CONFIRMED |
| Spin transport is advective at zero background spin | CONFIRMED WITH QUALIFICATIONS |
| Spin sector factorizes from the acoustic determinant | CONFIRMED |
| Nonzero spin time coupling changes the determinant | CONFIRMED negative control |
| Nonzero background spin changes the acoustic block | CONFIRMED negative control |
| Ensemble assumptions follow from an action | UNRESOLVED |
| Full tensor spin dynamics | BLOCKED |
| Regular causal bounce | NOT ESTABLISHED |
| Baby universe | NO EVIDENCE |

## 3. What is new

Phase 10 identified the full Weyssenhoff principal symbol as the strongest open lead. Phase 11 shows that, under the existing declared ensemble, the derivative-stress sector is structurally non-propagating: it contributes zero-speed advective modes and a heat flux that averages to zero. The reduced acoustic obstruction is therefore not an artifact of dropping the derivative stress in the mean-field model.

The result also explains exactly where a different answer could come from: a nonzero spin background, nonideal spin dynamics, anisotropic correlations, noncommuting averaging, or a different matter action.

## 4. What is not claimed

Phase 11 does not claim:

* that the full Weyssenhoff principal symbol is solved;
* that the ensemble assumptions are physically correct;
* that the selected model is a complete theory;
* that a bounce exists in any alternative model;
* that a black hole creates a universe;
* that the Phase 9 no-go applies to all spin fluids.

## 5. Decision rationale

The result is neither a clean GO nor a clean NO-GO for the broader research question. It is a conditional confirmation of the existing reduced bound plus a precise map of the remaining assumptions. The appropriate decision label is therefore CONDITIONAL.

## 6. What would change the decision

A future derivation of:

* a polarized Weyssenhoff background and its principal symbol;
* a noncommuting spin average with a microphysical source;
* an anisotropic spin correlation tensor;
* a kinetic closure with a different `q(n)` or spin-transport law;
* a Riemann–Cartan junction and boundary spin sector

could strengthen, weaken, or replace the Phase 11 lemma.

## 7. Validation

Independent symbolic audit: **11 checks, PASS**, importing no historical research implementation.

Test suites run in Phase 11 with `PYTHONHASHSEED=0`:

```text
Root/Phase 1: 24    Phase 3: 4     Phase 4: 14    Phase 5: 20
Phase 6: 5         Phase 7: 5     Phase 8: 5     Phase 9: 9
Phase 10: 10       Phase 11: 5
total: 101 passed, 0 failed
```

The Phase 8, 9 and 10 manifests and the 14-file Zenodo receipt pass. The tracked diff since `c1bfbac` contains only `research/v11/`. `pip check` still reports the pre-existing `transformers`/`huggingface-hub` conflict.

## 8. Final statement

> Within the declared ideal zero-mean isotropic Weyssenhoff ensemble, the derivative spin stress does not change the acoustic characteristic determinant. The Phase 9 matter-block causal bound remains the mean-field bound. Outside that ensemble, the full principal-symbol question remains open, and no regular causal bounce or baby universe has been established.
