# Phase 9 — bounce-condition derivation

## 1. Question

Is `q>rho/2` for radiation really a bounce condition, and is it comparable to
the causal bound?

It is a necessary positive-acceleration condition at a turning point.  It is
not sufficient for a bounce, and it is not a theorem about every bounce
definition.

## 2. FLRW equations

For a homogeneous slice with lapse `N=1`, scale factor `a`, spatial curvature
`k`, effective density `rho_eff` and effective pressure `p_eff`:

```text
constraint:    H^2+k/a^2 = (kappa/3)*rho_eff
conservation:  d_t(rho_eff)+3*H*(rho_eff+p_eff) = 0
acceleration:  a_ddot/a = -(kappa/6)*(rho_eff+3*p_eff).
```

The acceleration identity follows by differentiating the constraint and
substituting conservation; it does not depend on the sign convention of the
spatial Einstein equation.  The independent audit verifies this algebra.

With the selected source,

```text
rho_eff = rho-q
p_eff   = w*rho-q
rho_eff+3*p_eff = (1+3*w)*rho-4*q
```

so

```text
a_ddot/a = -(kappa/6)*[(1+3*w)*rho-4*q].
```

Positive acceleration is equivalent to

```text
q > (1+3*w)*rho/4,       x > (1+3w)/4.
```

For radiation, `x>1/2`.

## 3. Necessary, not sufficient

At a turning point `H=0`.  A regular minimum also needs

1. `a>0`;
2. `H=0`;
3. `a_ddot>0` (equivalently `H_dot>0` at the turn);
4. a solution continuing through the turn;
5. bounded constraints and curvature;
6. regular center/boundary data.

The inequality supplies only item 3.  A point with `H!=0` and positive
acceleration is not a bounce.  A point with `H=0` and positive acceleration can
still fail if the solution is not regular or the constraints are inconsistent.

In a flat model, `H=0` implies `rho_eff=0`, hence `x=1`.  The inequality is
then satisfied for `w<1`, but the causal bound is badly violated.  In a closed
model, `H=0` implies `rho_eff=3/(kappa*a^2)>0`, so `x<1`; the causal question
must be checked separately.

## 4. What happens at the threshold?

At

```text
x = (1+3w)/4
```

the effective source has

```text
rho_eff = 3*(1-w)*rho/4
p_eff   = (w-1)*rho/4
W       = (1-w)*rho/2 > 0       (w<1)
```

and

```text
c_s^2 = -(1+2w).
```

For radiation this is `-5/3`.  Thus the positive-acceleration threshold lies in
the gradient-instability region of the reduced matter block.  It is not a
causal sound speed.

At the same point:

```text
WEC: rho_eff > 0
NEC: W > 0
SEC: rho_eff+3*p_eff = 0
DEC: holds for 0<=w<=1
```

So the threshold is exactly the strong-energy-condition boundary.  It violates
no other standard energy condition for `w<1`.  The obstruction is not an
energy-condition failure.

## 5. Flat turning point

For `k=0`, `H=0` gives `rho_eff=0`, hence `q=rho` and `x=1`.  Then

```text
W = (w-1)*rho < 0       (w<1)
c_s^2 = w+2 > 1        (w>=0).
```

For radiation, `c_s^2=7/3`.  This is the homogeneous spin-supported turn
discussed in Phases 3 and 4.  It is a formal minimum of the reduced ODE, but it
is outside the matter causal domain and has a wrong-sign kinetic term.  Its
finite curvature at the instant (Section 9 of this phase) does not make it a
physically admissible bounce.

## 6. Closed turning point

For `k=+1`, `H=0` gives

```text
1/a^2 = (kappa/3)*rho_eff
y := rho_eff/rho = 3/(kappa*rho*a^2) = 1-x.
```

The causal bound requires

```text
y >= 1-w*(1+w)/2.
```

Positive acceleration requires

```text
y < 1-(1+3w)/4.
```

The two ranges are separated by

```text
[1-w*(1+w)/2] - [1-(1+3w)/4]
  = (1-w)*(1+2w)/4 > 0       (0<=w<1).
```

Thus closed curvature does not rescue the bounce.  For `0<=w<1` there is no
turning point satisfying both conditions.  (For `w=1` the meeting is at
`y=0`, `x=1`, `W=0`, again degenerate.)

## 7. Parameter-space statement

```text
causal:                 x <= w*(1+w)/2
positive acceleration:  x >  (1+3w)/4
gap:                    (1-w)*(1+2w)/4 > 0   (0<=w<1).
```

For radiation:

```text
causal:       x <= 2/9
acceleration: x >  1/2
gap:          5/18.
```

There is no common point.  For `w=1` the expressions meet at `x=1`, but `W=0`
there, so the acoustic mode is not defined.

## 8. Is positive acceleration necessary for every "bounce"?

No.  It is necessary for a smooth homogeneous scale-factor minimum.  In an
inhomogeneous spherical spacetime, one can define:

* a local minimum of areal radius (`H_perp=0`, `D_t H_perp>0`);
* a local volume-expansion turn (`Theta=0`, `Theta_dot>0`);
* a turn of only the radial expansion;
* a turning point inside a trapped region;
* a global causal completion.

These are different.  An areal-radius turn can occur while the volume
expansion is still negative.  A trapped-region turn is not an untrapping.  None
of them is automatically a separate expanding universe.  Phase 9 classifies
them separately in
[08_ALTERNATIVE_BOUNCE_CONDITIONS](08_ALTERNATIVE_BOUNCE_CONDITIONS.md).

## 9. Contraction argument

Along the selected no-production closure,

```text
x proportional to a^(-3*(1-w)).
```

For `0<=w<1`, `x` increases as the universe contracts.  A trajectory in the
causal domain must cross `x=w*(1+w)/2` before reaching
`x=(1+3w)/4`.  Thus the incompatibility is not only a static pointwise
comparison: within this homogeneous closure, the contraction itself drives
the model out of the causal domain before a spin-supported acceleration turn.

## 10. Result

> The threshold `q>(1+3w)*rho/4` is a necessary positive-acceleration
> condition at a turning point, not a bounce criterion.  For `0<=w<1` it has
> no common point with the reduced-matter causal bound.  At the threshold the
> acoustic speed is `-(1+2w)`, while the WEC, NEC and (for `w<1`) DEC still
> hold; only the SEC is saturated.  The homogeneous flat turn at `x=1` has
> `c_s^2=w+2>1`.  No regular causal bounce is established.
