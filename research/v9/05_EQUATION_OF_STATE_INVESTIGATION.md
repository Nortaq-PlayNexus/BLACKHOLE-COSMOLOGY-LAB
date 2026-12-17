# Phase 9 — equation-of-state investigation

## 1. Question

Is the causal-bound versus bounce-threshold conflict specific to radiation, or
does it persist across physically defensible equations of state?

The comparison uses the same reduced Weyssenhoff closure for every `w`:

```text
p = w*rho
q = alpha*n_f^2
rho_eff = rho-q
p_eff = p-q
x = q/rho
causal bound:        x <= w*(1+w)/2
acceleration:        x >  (1+3w)/4
gap:                 (1-w)*(1+2w)/4.
```

The same closure is used so that the comparison is controlled.  It does not
mean every `w` has a valid microscopic realization.

## 2. Summary table

| `w` | Matter interpretation | Causal bound | Bounce threshold | Gap | Result |
|---:|---|---:|---:|---:|---|
| `0` | pressureless dust-like matter | `0` | `1/4` | `1/4` | any positive spin is already outside the causal block |
| `1/3` | radiation | `2/9` | `1/2` | `5/18` | no overlap |
| `1/2` | soft effective matter | `3/8` | `5/8` | `1/4` | no overlap |
| `2/3` | stiff-ish effective matter | `5/9` | `3/4` | `7/36` | no overlap |
| `1` | stiff matter | `1` | `1` | `0` | meets only at `W=0` |

For all `0<=w<1`, the threshold is above the causal bound.  The conflict is not
specific to radiation.

## 3. Dust-like `w=0`

The causal bound is `q<=0`.  Since `q>=0`, the only causal point is `q=0`.
Any positive spin correction makes

```text
c_s^2 = -2q/(rho-2q) < 0
```

while `W=rho-2q>0` for `q<rho/2`.  Thus the reduced dust model loses
hyperbolicity immediately when spin is added.  The acceleration threshold is
`q>rho/4`, which is even farther away.

Physical interpretation: pressureless matter is a useful background limit,
but it is not a complete spin-fluid description.  The result is a warning, not
a claim that no fermionic dust model can be causal with a different closure.

## 4. Radiation `w=1/3`

This is the reference case.

```text
causal:       q <= 2*rho/9
acceleration: q >  rho/2
```

At the acceleration threshold `c_s^2=-5/3`; at the flat turn `c_s^2=7/3`.
Radiation is the best-motivated case for the selected source because the raw
equation of state matches the ultrarelativistic spin fluid.  It still fails.

## 5. Soft matter `w=1/2`

```text
causal:       q <= 3*rho/8
acceleration: q >  5*rho/8
```

The gap is `rho/4`.  At the threshold `c_s^2=-2`.  This is not a standard
fundamental equation of state; it is an interpolation used to test whether
radiation is special.  It is not.

## 6. Stiff-ish matter `w=2/3`

```text
causal:       q <= 5*rho/9
acceleration: q >  3*rho/4
```

The gap is `7*rho/36`.  At the threshold `c_s^2=-7/3`.  The pattern persists.

## 7. Stiff matter `w=1`

For `W>0`:

```text
c_s^2 = 1
```

for every `q<rho`.  The causal bound and the acceleration threshold both equal
`rho`.  At `q=rho`, `W=0` and the acoustic mode is undefined.  There is no
strict regular bounce; the only meeting is the degenerate boundary.

Stiff matter is the limiting causal equation of state in this family.  It does
not rescue the bounce.

## 8. Negative `w`

For `-1<w<0`:

```text
w*(1+w)/2 < 0,
(1+3w)/4 may be positive or negative.
```

Since `q>=0`, the causal bound `x<=w*(1+w)/2` cannot hold for positive `x`
(except `x=0`).  The effective matter is exotic (negative pressure).  For
`w=-1`, `W=-2q` if `q>0`, the kinetic term has the wrong sign, and the NEC is
violated.  For `w<-1`, `W<0` for all `q>=0`.

These are not physically defensible radiation-collapse equations of state.
They are recorded to show that a negative-`w` choice is not a legitimate way to
evade the inequality.

## 9. `w>1`

For `W>0`, `c_s^2<=1` requires `w<=1`.  Thus `w>1` is outside the causal domain
even at zero spin.  A superluminal fluid can be written on paper, but it is not
a physically admissible route to a bounce.

## 10. Dynamic `w`

If `w` changes during contraction, the inequality applies pointwise at the
would-be bounce with the local value of `w`.  A phase transition or
particle-production epoch could change the closure, but that requires a new
thermodynamic model, a new principal symbol and a new conservation law.
Nothing in Phase 9 supplies it.  A dynamic `w` is not a free parameter that can
be adjusted after the fact.

## 11. What would a defensible alternative require?

At minimum:

1. a specified matter action or kinetic model;
2. a derived pressure and density relation, not an arbitrary `w`;
3. a causal principal symbol with real, subluminal speeds;
4. standard or explicitly justified energy-condition behavior;
5. a conserved source consistent with the Einstein equations;
6. a regular turn with `H=0` and positive acceleration;
7. a continuation through the turn with bounded curvature and constraints.

No equation of state in the investigated family satisfies all of these with the
selected spin closure.

## 12. Result

> The incompatibility holds for every `0<=w<1` in the selected closure.  Dust
> is even more restrictive, stiff matter meets only at a degenerate boundary,
> and negative or superluminal `w` is not a physically defensible escape.  No
> equation of state was chosen merely because it permits a bounce.
