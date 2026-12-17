# Phase 10 — full retrospective scientific audit (Phases 1–9)

## 1. Overall decision

### **B — CONFIRMED WITH QUALIFICATIONS**

The main scientific conclusions of Phases 1–9 survive independent reconstruction, but several statements require narrower wording or a corrected cross-phase attribution.

```text
equations found to be materially wrong:  none in the audited reduced models
main conclusions reproduced:             yes
qualifications/corrections:               yes
new collapse solver:                      no
baby universe established:                no
```

The most important qualification is that the historical `a_b=0.2` bounce is the **flat Phase 3 homogeneous reduced ODE**, not the closed Phase 4 Tolman turning point. Under the Phase 9 reduced-matter causal bound it is not physically admissible: the trajectory crosses `q/rho=2/9` at `a≈0.4243`, `q/rho=1/2` at `a≈0.2828`, and `W=0` at `a≈0.2449` before reaching the turn at `a=0.2`.

## 2. What was independently reproduced

* The Phase 1 production equations and FLRW reductions at source level.
* The spin coefficients `q=κ(ℏc)²n_f²/32` and `q_D=9κ(ℏc)²n_f²/16`, kept separate.
* The flat homogeneous turning point `a_b=0.2` and `t_b≈0.1850973`.
* The Phase 9 matter-block principal symbol and the bound `q<=w(1+w)rho/2`.
* The gap `(1-w)(1+2w)rho/4` and the absence of overlap for `0<=w<1`.
* The energy-condition boundaries, including the fact that all standard energy conditions hold at the causal bound.
* The Phase 5 trapped-slice diagnostics: 22 trapped samples and `min(chi)=-0.046199950192132994` for V5-EXP-012/013.
* The conditional nature of the Phase 7 isotropy preservation.
* The Phase 8 coupled-system NO-GO.

## 3. What requires qualification

1. **Phase 3/4 attribution.** `a_b=0.2` belongs to the flat Phase 3 reduced ODE. The closed Phase 4 lower turning point has `x>=1/2` and is also outside the reduced causal bound.
2. **Phase 8/9 causal wording.** The bound is a reduced matter-block hyperbolicity/subluminality condition, not full Einstein–Cartan causality.
3. **Source metadata.** The Phase 7/8 alternate title for arXiv:1410.3881v2 is unconfirmed; the inspected source is *Universe in a black hole in Einstein–Cartan gravity* (ApJ 832, 96 (2016)). Phase 2 already used the correct title.
4. **Phase 6 reproducibility.** The covariant audit is hash-order sensitive in SymPy. `PYTHONHASHSEED=0` completes in about 9 s; an unseeded run entered a long factorization and was terminated.
5. **Phase 5 interpretation.** The trapped region is local initial data, not a black hole, event horizon, collapse, or bounce.

## 4. Layout

| File | Content |
|---|---|
| [00_PHASE10_SCOPE_AND_INITIAL_STATE](00_PHASE10_SCOPE_AND_INITIAL_STATE.md) | Starting state, preservation, scope |
| [01_COMPLETE_PHASE_CHRONOLOGY](01_COMPLETE_PHASE_CHRONOLOGY.md) | Phase-by-phase reconstruction |
| [02_FUNDAMENTAL_EC_EQUATION_AUDIT](02_FUNDAMENTAL_EC_EQUATION_AUDIT.md) | Einstein–Cartan conventions and coefficients |
| [03_PHASE4_BOUNCE_RECONSTRUCTION](03_PHASE4_BOUNCE_RECONSTRUCTION.md) | Independent bounce reproduction |
| [04_PHASE9_CAUSAL_BOUND_RECONSTRUCTION](04_PHASE9_CAUSAL_BOUND_RECONSTRUCTION.md) | Causal-bound audit |
| [05_BOUNCE_CAUSALITY_COMPATIBILITY](05_BOUNCE_CAUSALITY_COMPATIBILITY.md) | Direct threshold comparison |
| [06_ENERGY_CONDITION_AND_STABILITY_AUDIT](06_ENERGY_CONDITION_AND_STABILITY_AUDIT.md) | Energy, hyperbolicity, stability |
| [07_INHOMOGENEOUS_COLLAPSE_REASSESSMENT](07_INHOMOGENEOUS_COLLAPSE_REASSESSMENT.md) | Phases 5–8 |
| [08_SPIN_MODEL_COMPARISON](08_SPIN_MODEL_COMPARISON.md) | Weyssenhoff, Dirac, kinetic, anisotropic |
| [09_NUMERICAL_AND_SOFTWARE_AUDIT](09_NUMERICAL_AND_SOFTWARE_AUDIT.md) | Tests, dependencies, hash-order issue |
| [10_OVERLOOKED_FINDINGS_AND_NEW_LEADS](10_OVERLOOKED_FINDINGS_AND_NEW_LEADS.md) | Adversarial findings |
| [11_INDEPENDENT_VALIDATION_REPORT](11_INDEPENDENT_VALIDATION_REPORT.md) | Audit and test totals |
| [12_FINAL_PHASE10_DECISION](12_FINAL_PHASE10_DECISION.md) | Decision framework answers |
| [13_LIMITATIONS_AND_RECOMMENDED_NEXT_RESEARCH](13_LIMITATIONS_AND_RECOMMENDED_NEXT_RESEARCH.md) | What remains possible |

Supporting material is in `engine/`, `verification/`, `validation/`, `tests/`, `experiments/`, `sources/` and `artifacts/`.

## 5. Reproduction

```text
python research/v10/verification/independent_phase10_audit.py --output research/v10/artifacts/independent_phase10_audit.json
python research/v10/engine/retrospective_calculations.py --output-dir research/v10/artifacts
python research/v10/validation/run_phase10_validation.py --output-dir research/v10/artifacts
python -m pytest research/v10/tests -q
```

## 6. Plain-English summary

Nine phases of work mostly got the mathematics right. The one big catch is that the original "bounce" was a solution of a simplified equation that stops making physical sense before it reaches the bounce: the matter's wave speed goes imaginary first. So the bounce is a real mathematical turning point of that equation, but not a physically admissible bounce. The trapped region found in Phase 5 is also real initial data, but it is not a black hole or a new universe. No evidence for a baby universe was found, and no alternative model in this audit produced a defensible bounce.
