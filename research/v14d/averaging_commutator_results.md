# Averaging-commutator results

Source: `verification/averaging_numerical_checks.py`; artifact `artifacts/averaging_commutator_results.json`.

All results are exact SymPy results.

| Case | Domain | Weight | Direct commutator | Formula | Match |
|---|---|---|---|---|---|
| Fixed domain, uniform weight | `[0,1]` | `1` | `0` | `0` | yes |
| Moving domain, uniform weight | `[0,x]` | `1` | `-7*x/6` | `-7*x/6` | yes |
| Fixed domain, x-dependent weight | `[0,1]` | `1+x*y` | `-1/(3*(x+2)^2)` | `-1/(3*(x+2)^2)` | yes |
| Time-dependent domain | `[0,t]` | `1` | `-7*t/6` | `-7*t/6` | yes |

## Nonlinear ensemble comparison

Background `S in {-1,1}`, mean zero, `F(S)=S^2`.

| Perturbation | Mean perturbation | `<F(S+dS)>` | `F(<S>+<dS>)` | First-order difference | Second-order difference |
|---|---:|---:|---:|---:|---:|
| Correlated `[-1,1]` | 0 | 4 | 0 | 2 | 4 |
| Anticorrelated `[1,-1]` | 0 | 0 | 0 | -2 | 0 |
| Constant shift `[1,1]` | 1 | 2 | 1 | 0 | 1 |

## What this establishes

- Averaging and differentiation commute for a fixed domain with an `x`-independent weight.
- They do not commute for a moving domain or an `x`-dependent weight.
- The exact difference is given by the integral formula, not by a tautology.
- Zero mean perturbation is not enough for nonlinear averaging to commute: the correlated case has zero mean perturbation but a first-order difference of 2 and a total difference of 4.
- A constant shift has zero first-order difference but a nonzero second-order difference of 1.

## Consequence for Phase 14C

The Phase 14C `noncommuting_difference` and `commuting_case_vanishes` tests were tautologies. The corrected calculation shows that the Phase 14C claim was too weak: for quadratic spin sources, first-order commutation requires zero covariance, not merely zero mean.
