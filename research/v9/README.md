# Phase 9 — causal-domain bound, bounce compatibility and alternative matter models

## 1. Decision

### **A — ORIGINAL MODEL BOUNCE CONDITION INCOMPATIBLE**

For the selected random-spin/Weyssenhoff reduced matter model with
`0 <= w < 1`, the causal-domain bound and the positive-acceleration bounce
threshold have no common point.  The result is independently reconstructed;
it is not assumed from Phase 8.

```text
selected reduced model:     A, incompatible
alternative matter models:  no physically defensible regular bounce established
baby-universe hypothesis:   not supported by the investigated models
```

This is not a theorem about every Einstein–Cartan theory.  It is also not a
collapse simulation.

## 2. Central numbers

For the selected source

```text
s^2     = (hbar*c*n_f)^2/8
q       = kappa*s^2/4 = kappa*(hbar*c)^2*n_f^2/32
rho_eff = rho-q
p_eff   = p-q
p       = w*rho
x       = q/rho
```

the reduced matter block gives

```text
c_s^2 = [w*(1+w)-2*x] / [(1+w)-2*x]
W     = rho_eff+p_eff = rho*[(1+w)-2*x].
```

With `W>0`, the causal domain is

```text
0 <= c_s^2 <= 1
  <=>  x <= w*(1+w)/2   (for 0<=w<=1).
```

At a positive-acceleration turning point,

```text
a_ddot/a = -(kappa/6)*rho*[(1+3w)-4*x]
  =>  x > (1+3w)/4.
```

The gap is

```text
(1+3w)/4 - w*(1+w)/2 = (1-w)*(1+2w)/4.
```

For radiation `w=1/3`:

| Quantity | Value |
|---|---:|
| Causal bound | `2/9 = 0.2222...` |
| Positive-acceleration threshold | `1/2 = 0.5` |
| Gap | `5/18 = 0.2777...` |
| `c_s^2` at the threshold | `-5/3` |
| `c_s^2` at a flat turning point `x=1` | `7/3` |

The threshold is not a causal-domain point: it lies where the acoustic mode is
already imaginary.  At `x=2/3` the reduced time matrix is singular; beyond it
`W<0`.

## 3. What is and is not established

Established:

* the Phase 8 inequalities are algebraically correct within the declared
  reduced matter block;
* the incompatibility is exact for `0<=w<1`, not a numerical accident;
* the causal bound is a principal-symbol hyperbolicity/subluminality condition,
  not an energy condition;
* all standard energy conditions still hold at the causal bound for
  `0<=w<1`;
* the Dirac-spinor branch has no regular positive-acceleration bounce for
  nonnegative `w`;
* kinetic spin hydrodynamics is blocked by an unselected microscopic closure;
* an anisotropic phenomenological source can evade the scalar inequality only
  by adding underived freedoms, and is not equivalent to Weyssenhoff.

Not established:

* full Einstein–Cartan characteristic speeds;
* an inhomogeneous collapse or bounce;
* singularity avoidance;
* an event horizon or exterior match;
* a separate expanding universe or baby universe.

## 4. Layout

| File | Content |
|---|---|
| [00_INITIALIZATION_AND_SCOPE](00_INITIALIZATION_AND_SCOPE.md) | Starting state, preservation, scope |
| [01_PHASE8_RECONSTRUCTION](01_PHASE8_RECONSTRUCTION.md) | Independent reconstruction of Phase 8 |
| [02_CAUSAL_BOUND_DERIVATION](02_CAUSAL_BOUND_DERIVATION.md) | Principal symbol and causal bound |
| [03_BOUNCE_CONDITION_DERIVATION](03_BOUNCE_CONDITION_DERIVATION.md) | Acceleration threshold and turning points |
| [04_PARAMETER_SPACE_ANALYSIS](04_PARAMETER_SPACE_ANALYSIS.md) | Full parameter-space comparison |
| [05_EQUATION_OF_STATE_INVESTIGATION](05_EQUATION_OF_STATE_INVESTIGATION.md) | Equation-of-state family |
| [06_CAUSALITY_AND_ENERGY_CONDITIONS](06_CAUSALITY_AND_ENERGY_CONDITIONS.md) | Origin of the bound |
| [07_ALTERNATIVE_SPIN_MODELS](07_ALTERNATIVE_SPIN_MODELS.md) | Models A–D kept separate |
| [08_ALTERNATIVE_BOUNCE_CONDITIONS](08_ALTERNATIVE_BOUNCE_CONDITIONS.md) | Bounce definitions and horizons |
| [09_CURVATURE_AND_SINGULARITY_ANALYSIS](09_CURVATURE_AND_SINGULARITY_ANALYSIS.md) | Curvature, center, limitations |
| [10_INDEPENDENT_VERIFICATION](10_INDEPENDENT_VERIFICATION.md) | Audit, tests, hashes, preservation |
| [11_FINAL_SCIENTIFIC_DECISION](11_FINAL_SCIENTIFIC_DECISION.md) | Final decision and required answers |
| [12_LIMITATIONS_AND_NEXT_STEPS](12_LIMITATIONS_AND_NEXT_STEPS.md) | Outstanding work |

Supporting material:

* `engine/parameter_space.py` and `parameter_space.svg` in `artifacts/`;
* `verification/independent_phase9_audit.py`;
* `validation/run_phase9_validation.py`;
* `experiments/phase9_investigation_register.json`;
* `sources/bibliography.json`;
* `artifacts/sha256_manifest.json`.

## 5. Reproduction

```text
python research/v9/verification/independent_phase9_audit.py --output research/v9/artifacts/independent_phase9_audit.json
python research/v9/engine/parameter_space.py --output-dir research/v9/artifacts
python research/v9/validation/run_phase9_validation.py --output-dir research/v9/artifacts
python -m pytest research/v9/tests -q
```

No solver is run, and no trajectory is produced.

## 6. Plain-English summary

The spin correction can make gravity push outward, but the same correction
makes the matter's sound-like disturbance go imaginary before the push becomes
strong enough to turn a collapse around.  In the simple radiation model the
safe limit is `2/9` of the ordinary density, while the turn needs more than
`1/2`.  Those cannot both be true.  This does not prove that no universe can
form inside a black hole in every possible theory; it proves that this
particular spin-fluid recipe cannot do it without breaking its own
mathematical consistency.
