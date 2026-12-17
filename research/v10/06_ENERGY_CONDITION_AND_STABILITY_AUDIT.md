# Phase 10 — energy-condition and stability audit

## 1. Conditions are not interchangeable

For the effective source

```text
rho_eff = rho-q
p_eff   = p-q
W       = rho_eff+p_eff,
```

the standard pointwise conditions are

| Condition | Expression | Boundary in `x=q/rho` |
|---|---|---|
| WEC | `rho_eff>=0` | `x<=1` |
| NEC | `rho_eff+p_eff>=0` | `x<=(1+w)/2` |
| SEC | `rho_eff+3*p_eff>=0` | `x<=(1+3w)/4` |
| DEC | `rho_eff>=|p_eff|` | `x<=(1+w)/2` for `0<=w<=1` |

The DEC reduction uses `rho_eff-p_eff=(1-w)*rho>=0`.

## 2. Energy conditions versus hyperbolicity

The acoustic speed is

```text
c_s^2 = [w*(1+w)*rho-2*q]/W.
```

The causal/matter-domain condition is

```text
W>0, 0<=c_s^2<=1
  <=> q <= w*(1+w)*rho/2.
```

For `0<=w<1`:

```text
NEC boundary - causal bound
  = (1-w)*(1+w)/2 > 0

SEC boundary - causal bound
  = (1-w)*(1+2w)/4 > 0.
```

The causal bound is stricter than both. It is not an energy condition.

## 3. Radiation slice

| `x` | `W/rho` | `c_s^2` | WEC | NEC | SEC | DEC | Matter block |
|---:|---:|---:|---|---|---|---|---|
| `0` | `4/3` | `1/3` | yes | yes | yes | yes | hyperbolic |
| `2/9` | `8/9` | `0` | yes | yes | yes | yes | marginal |
| `1/3` | `2/3` | `-1/3` | yes | yes | yes | yes | imaginary |
| `1/2` | `1/3` | `-5/3` | yes | yes | boundary | yes | imaginary |
| `2/3` | `0` | undefined | yes | boundary | no | yes | singular |
| `1` | `-2/3` | `7/3` | boundary | no | no | no | ghost/acausal |

At `x=2/9` every standard energy condition holds. At `x=1/2` only the SEC is saturated; the NEC and WEC still hold. The first failure in the scan is loss of hyperbolicity at `x=2/9`, not an energy-condition failure.

## 4. Which conditions are actually required?

* **Mathematical validity of the reduced matter block:** `W!=0` and real characteristic speeds. Subluminality is required for a causal interpretation. This is the operative condition.
* **Physical admissibility:** the usual energy conditions are diagnostic, not automatic requirements. A bounce is expected to violate the SEC; that is not by itself an inconsistency.
* **Singularity theorems:** the SEC (or a related focusing condition) is used as a premise. Violating it can evade a singularity theorem, but does not by itself produce a regular bounce.
* **Thermodynamic stability:** requires more than `c_s^2>=0` (e.g., positive entropy production, dissipative coefficients, boundary data).

No standard energy condition is used as a premise of the Phase 9 causal-bound derivation.

## 5. Enthalpy and inertial mass

The effective enthalpy density is

```text
W = rho_eff+p_eff = (1+w)*rho-2*q.
```

`W>0` is the no-ghost condition for the reduced acoustic sector. `W=0` is degenerate; `W<0` reverses the kinetic sign. Positive energy density `rho_eff>0` does not imply `W>0`: at `x` between `(1+w)/2` and `1`, the WEC holds but the NEC fails and `W<0`.

## 6. Hyperbolicity, subluminality, stability

```text
hyperbolic acoustic block:  W>0 and c_s^2>0
marginal:                   W>0 and c_s^2=0
elliptic/imaginary:         W>0 and c_s^2<0
degenerate:                 W=0
wrong-sign/ghost:           W<0
subluminal:                 c_s^2<=1
```

For `0<=w<1`:

* `c_s^2>1` occurs only with `W<0`;
* `c_s^2<0` occurs for `2/9<x<2/3` in radiation;
* `W<0` occurs for `x>2/3` in radiation.

Stability of the full fluid would also require a dissipative analysis, which the model does not have.

## 7. Diagnostic versus requirement

| Statement | Status |
|---|---|
| WEC holds at the causal bound | diagnostic observation |
| NEC holds at the causal bound | diagnostic observation |
| SEC holds at the causal bound | diagnostic observation |
| SEC is violated at the acceleration threshold | mathematical identity |
| Causal bound is stricter than NEC/SEC | mathematical identity |
| Energy-condition violation causes the obstruction | rejected |
| Hyperbolicity is required for a meaningful acoustic analysis | model requirement |
| Full thermodynamic stability is established | not established |

## 8. Findings

**CONFIRMED**

* At the causal bound all standard energy conditions hold for `0<=w<1`.
* The acceleration threshold is the SEC boundary.
* The obstruction is a hyperbolicity/subluminality condition, not an energy-condition failure.

**CONFIRMED WITH QUALIFICATIONS**

* `c_s^2>=0` is a marginal stability condition for the acoustic mode, not a full stability proof.

**UNRESOLVED**

* Full thermodynamic and dissipative stability.
* Full EC characteristic structure.

## 9. Verdict

The Phase 9 claim survives: the bounce problem is not simply an energy-condition conflict. The model fails the acoustic hyperbolicity requirement before it violates the standard energy conditions.
