# Phase 14C test-quality audit

## 1. Method

Each Phase 14C check was read at its source. For each, this audit records what is actually evaluated, what proposition is established, which assumptions are imported, whether it is independent of the derivation being tested, whether PASS is meaningful, and what stronger check is needed.

## 2. `spin_normalization_checks.py`

| Check | What it evaluates | Proposition established | Assumptions imported | Independent? | PASS meaningful? | Stronger test needed |
|---|---|---|---|---|---|---|
| `spatial_bivector_invariant` | `1/2 S_ij S^ij` for `S_ij=epsilon_ijk s^k` | spatial bivector invariant equals `s_i s^i` | Euclidean epsilon convention | yes | yes | test with a general antisymmetric 3x3 matrix, not only epsilon form |
| `normalization_ratio_formula` | `(4*lambda^2)-(4*lambda^2)=0` | none; it restates the definition | none | no | **no, tautological** | derive the ratio from a spin-current definition or remove it |
| `coefficient_agreement_lambda` | solve `4*lambda^2=1` | `lambda=1/2` given the ratio formula | ratio formula | partly | conditional only | establish `S_BHL=lambda*S_project` from source definitions |
| `scaled_gap_identity` | `(threshold-causal)-((1-w)(1+2w)/(4R))=0` | algebraic identity for `p=w*rho`, `q_R=R*q` | barotropic EOS, `q proportional to n^2`, `x=q/rho` | no | conditional | derive the gap from the full reduced equations with explicit conservation |
| `scaled_gap_positive_for_0_le_w_lt_1` | `solveset(gap>0)` | positivity of the algebraic gap | gap expression | no | conditional | independent numerical or symbolic proof without the gap expression |
| `bounce_scale_scaling` | `sqrt(R*q0/rho0)-sqrt(R)*sqrt(q0/rho0)=0` | square-root factorization | flat turn `x=1` and `a_b=sqrt(q/rho)` not tested | no | **weak** | derive `a_b` from the Friedmann constraint for flat and closed cases |
| `noncommuting_difference` | `(C+dS/dx)-(dS/dx+C)=0` | commutativity of addition | none | no | **no, tautological** | explicit weighted-average integral with a nontrivial measure |
| `commuting_case_vanishes` | substitute `C=0` into `C` | none | none | no | **no, tautological** | compare explicit averaging domains |
| `displayed_coefficient_difference_if_identified` | `kappa*s2-kappa*s2/4=3*kappa*s2/4` | arithmetic identity | assumes `S^2=s^2` | no | arithmetic only | prove or refute `S^2=s^2` from definitions |

## 3. `test_phase14c.py`

| Test | What it evaluates | Status |
|---|---|---|
| `test_symbolic_checks_pass` | repeats the aggregate boolean from the same functions | regression only; not independent |
| `test_source_register_records_access_status` | string fields in JSON | meaningful provenance check |
| `test_assumption_register_keeps_rejected_claims` | classification strings | meaningful bookkeeping |
| `test_results_record_gates_and_decision` | substring presence | weak documentation check |
| `test_required_reports_exist` | file existence | reproducibility check only |

No test compares an independently implemented derivation with the primary implementation.

## 4. Report-level audit

| File | Finding |
|---|---|
| `averaging_linearization_comparison.md` | Argues commutativity at first order; no explicit averaging measure or integral derivation. The claim is conditional, not proven. |
| `random_spin_coefficient_derivation.md` | The chain is explicit, but `s^2=(hbar*c*n_f)^2/8` is imported from the Poplawski statistical average, not derived. |
| `bounce_sensitivity_to_spin_normalization.md` | The `1/R` threshold scaling is correct algebra, but the flat-turn `x=1` and `a_b=sqrt(q/rho)` inputs are not independently derived there. Curvature is not treated. |
| `matter_principal_symbol_v2.md` | A conditional zero-background-spin block, not a fully constrained symbol. |
| `phase14c_results.md` | Gate labels are consistent with the text, but GATE G's PASS is only for the algebraic scaling family. |
| `assumption_register.json` | Correctly keeps A1 UNVERIFIED and A7/A9 REJECTED. |

## 5. Summary

Meaningful PASS results:

* the spatial bivector contraction;
* the source-register access status;
* the assumption-register bookkeeping;
* the algebraic gap identity under its assumed inputs.

Tautological or non-independent PASS results:

* `normalization_ratio_formula`;
* `noncommuting_difference`;
* `commuting_case_vanishes`.

Weak or conditional PASS results:

* `bounce_scale_scaling`;
* `scaled_gap_identity`;
* `coefficient_agreement_lambda`.

The Phase 14C aggregate `all_checks_pass` boolean is therefore not sufficient evidence for its averaging or normalization conclusions. Phase 14D must replace the averaging tautology with an explicit measure and independently derive the bounce conditions.
