# Phase 9 — causality and energy conditions

## 1. Four different questions

The Phase 8 phrase "causal-domain restriction" can be read in several ways.
They must be kept separate.

| Question | Mathematical object | What a failure means |
|---|---|---|
| Is the matter block hyperbolic? | principal symbol; real characteristic speeds | imaginary speed, elliptic/gradient instability |
| Are characteristics subluminal? | `c_s^2<=1` | spacelike propagation |
| Do energy conditions hold? | `rho_eff`, `W`, `rho_eff+3p_eff`, etc. | negative energy or focusing test |
| Is the full Einstein–Cartan system causal and well posed? | coupled gauge-fixed symbol plus constraints, boundaries, junction | not established |

Only the first two are addressed by the reduced matter symbol.  The fourth is
not available because no complete coupled evolution system has been selected.

## 2. Effective source

For the selected Weyssenhoff reduction:

```text
rho_eff = rho-q
p_eff   = p-q
W       = rho_eff+p_eff = (1+w)*rho-2*q.
```

Energy-condition boundaries:

```text
WEC: rho_eff >= 0              x <= 1
NEC: rho_eff+p_eff >= 0        x <= (1+w)/2
SEC: rho_eff+3*p_eff >= 0      x <= (1+3w)/4
DEC: rho_eff >= |p_eff|        x <= (1+w)/2   (0<=w<=1).
```

The DEC reduction uses `rho_eff-p_eff=(1-w)*rho>=0` for `w<=1` and
`rho_eff+p_eff>=0`.

## 3. Causal-bound comparison

The causal bound is

```text
x <= w*(1+w)/2.
```

Compare:

```text
NEC boundary - causal bound
  = (1+w)/2 - w*(1+w)/2
  = (1-w)*(1+w)/2 >= 0.

SEC boundary - causal bound
  = (1+3w)/4 - w*(1+w)/2
  = (1-w)*(1+2w)/4 >= 0.
```

For `0<=w<1`, both differences are strictly positive.  The causal bound is
therefore stricter than the NEC and the SEC.  It is not an energy condition.

At the causal bound itself, all standard energy conditions hold for
`0<=w<1`:

```text
rho_eff        = rho*(1-w*(1+w)/2) > 0
rho_eff+p_eff  = rho*(1+w)*(1-w) > 0
rho_eff+3p_eff = rho*(1-w)*(1+2w) > 0.
```

Thus the first failure in the parameter scan is hyperbolicity, not energy.

## 4. Radiation boundary table

| `x` | `W/rho` | `c_s^2` | WEC | NEC | SEC | DEC | Causal block |
|---:|---:|---:|---|---|---|---|---|
| `0` | `4/3` | `1/3` | yes | yes | yes | yes | yes |
| `2/9` | `8/9` | `0` | yes | yes | yes | yes | marginal |
| `1/3` | `2/3` | `-1/3` | yes | yes | yes | yes | no (imaginary) |
| `1/2` | `1/3` | `-5/3` | yes | yes | boundary | yes | no (imaginary) |
| `2/3` | `0` | undefined | yes | boundary | no | yes | no (singular) |
| `1` | `-2/3` | `7/3` | boundary | no | no | no | no (ghost/acausal) |

The acceleration threshold is `x=1/2`; the causal bound is `x=2/9`; the NEC
boundary is `x=2/3`; the WEC boundary is `x=1`.

## 5. What is a "causality" statement?

The reduced statement is:

> If `W>0` and `0<=c_s^2<=1`, the two acoustic characteristics of the reduced
> matter block lie inside the local null cone.

This is a statement about the principal symbol of a three-variable matter
block in a local inertial frame.  It is not:

* a proof that the full nonlinear system has a domain of dependence;
* a proof that the Einstein–Cartan constraints propagate;
* a proof that the boundary problem is well posed;
* a proof that no other mode (tensor, spin, constraint) is acausal.

Those require the full coupled analysis.  The reduced result is nevertheless
necessary: if the matter block itself has imaginary or superluminal modes, the
full system cannot be a standard causal hyperbolic system with that matter
sector.

## 6. Why the distinction matters for the bounce

Positive acceleration requires

```text
rho_eff+3p_eff < 0,
```

which is exactly SEC violation.  A bounce is therefore an SEC-violating
event.  But the causal bound is stricter than the SEC for `0<=w<1`.  Between
the causal bound and the SEC boundary the model has

```text
W>0,  c_s^2<0,  SEC still satisfied.
```

So the model does not merely need to violate an energy condition to bounce; it
must first become non-hyperbolic.  That is a stronger and different obstruction.

At the threshold:

```text
c_s^2 = -(1+2w) < 0,
W > 0,
NEC and WEC hold (w<1),
SEC = 0.
```

The bounce threshold is not a point where the fluid is healthy but the
acceleration changes sign.  It is a point where the acoustic mode is already
imaginary.

## 7. Spin averaging and frame dependence

`rho`, `q`, `W` and `c_s^2` are scalar quantities in the comoving frame.  The
ratio `x=q/rho` is frame-independent under a common rescaling only if both
densities are measured in the same frame; here they are.  The bound is
model-specific because `q` depends on the spin averaging law:

```text
c_s^2 = [w*(1+w)*rho-n*q'(n)] / [(1+w)*rho-2*q].
```

A different averaging law changes the characteristic speeds.  It also changes
the conservation law unless `n*q'(n)=2*q`.  One cannot keep the Phase 8
conservation equations and insert a different `q(n)` into the bound.

## 8. Full-system status

The following are not available:

* a gauge-fixed coupled Einstein–Cartan evolution system;
* the full spin-current principal part;
* constraint propagation;
* center and outer characteristic data;
* a Riemann–Cartan junction prescription;
* a global causal structure.

Therefore the full-system causality classification is **BLOCKED**.  The
reduced matter-block classification is **CONDITIONAL** and is the only one used
in the Phase 9 parameter analysis.

## 9. Result

> The Phase 8 bound is a reduced matter-block hyperbolicity and subluminality
> condition.  It is not an energy condition, and for `0<=w<1` it is stricter
> than the NEC and SEC.  The bounce threshold is the SEC boundary, where the
> acoustic speed is already imaginary.  Full Einstein–Cartan causality remains
> an open, blocked question.
