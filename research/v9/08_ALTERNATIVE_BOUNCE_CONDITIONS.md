# Phase 9 — alternative bounce conditions

## 1. Why the definition matters

"Bounce" is used for several different events.  They have different
mathematical conditions and different physical implications.  A local turning
point of one variable is not automatically a nonsingular spacetime, and a
trapped surface is not a new universe.

For the spherical metric

```text
ds^2 = N^2 dt^2 - A^2 dr^2 - R^2 dOmega^2
```

define

```text
D_t = N^(-1)*partial_t
D_r = A^(-1)*partial_r
U   = D_r R
H_r = D_t A/A
H_perp = D_t R/R
Theta = H_r+2*H_perp.
```

## 2. Seven definitions

| # | Definition | Local condition | What it would establish | What it would not establish | Phase 9 status |
|---|---|---|---|---|---|
| 1 | Homogeneous scale-factor bounce | `H=0`, `H_dot>0` (or `a_ddot>0`) | a minimum of `a(t)` in FLRW | inhomogeneous regularity; trapping; separate universe | inequalities analyzed; no causal point |
| 2 | Local areal-radius minimum | `H_perp=0`, `D_t H_perp>0` | a shell's areal radius turns | volume turn; untrapping; global bounce | BLOCKED: no dynamics |
| 3 | Local volume-expansion turn | `Theta=0`, `Theta_dot>0` | a turn of the volume expansion | areal-radius turn; isotropy; untrapping | BLOCKED: no dynamics |
| 4 | Regular spherical dynamical bounce | 1–3 plus finite curvature, bounded constraints, regular center/boundary, continued solution | a regular local spacetime transition | global completion; exterior; baby universe | BLOCKED: no solution |
| 5 | Bounce inside a trapped region | a turning point with both null expansions negative nearby | a turn while trapped | that the region untraps | BLOCKED/NOT ESTABLISHED |
| 6 | Globally completed black-hole interior | 4 plus junction/exterior and global causal structure | a completed interior geometry | that it connects to another universe | BLOCKED: no junction |
| 7 | Separate expanding cosmological region | 6 plus causal disconnection/topology or white-hole continuation | a distinct region | nothing by itself about observers or quantum gravity | NOT ESTABLISHED |

## 3. Homogeneous FLRW

In homogeneous FLRW:

```text
H_perp = H = a_dot/a
Theta  = 3*H
R      = a*sin(r)
```

At `H=0`, all three of the scale factor, areal radius and volume expansion have
a turning point.  A smooth minimum requires

```text
H=0,   H_dot>0,   a>0.
```

Since `a_ddot/a=H_dot+H^2`, this is equivalent to `a_ddot>0` at the turn.
Thus positive acceleration is necessary for a smooth homogeneous bounce.  It
is still not sufficient for a regular spacetime without curvature and
constraint checks.

## 4. Inhomogeneous spherical spacetime

The three expansion variables need not vanish together.

* `H_perp=0` while `H_r<0`: the areal radius turns but the volume still
  contracts.
* `Theta=0` while `H_perp!=0`: the volume turns but the areal radius may not.
* `H_r=0` while `H_perp<0`: only the radial expansion turns.

A local areal-radius turn can therefore occur inside a collapsing region.  It
is not a volume bounce and it is not an untrapping event.

The null expansions in the Phase 4 homogeneous diagnostic are

```text
theta_out = 2*(a_dot*sin(R)+cos(R))/R
theta_in  = 2*(a_dot*sin(R)-cos(R))/R.
```

A future-trapped sphere has both negative in the chosen patch.  A turning
point of the areal radius does not by itself change the signs of both null
expansions.  Horizon and trapped-surface language must be tied to the actual
null expansions of the evolving solution, not inferred from `H=0` or from a
density maximum.

## 5. Positive acceleration is not a universal definition

The Phase 8 inequality is a condition for definition 1.  It is not necessary
for definitions 2, 3 or 5 as stated, because those can occur with different
signs of the other expansion scalars.  It is also not sufficient for
definition 4, 6 or 7, which require additional regularity, junction and global
information.

Conversely, a model could satisfy a generalized acceleration condition and
still fail to be a bounce because:

* the areal radius continues to decrease;
* the volume expansion does not turn;
* a curvature invariant diverges;
* the constraints are not preserved;
* the solution cannot be continued through the turn;
* the exterior is not matched.

## 6. What would be needed to realize each

Definition 2 or 3: a coupled spherical evolution with center and outer data, a
constraint-preserving scheme, and curvature diagnostics.  None exists.

Definition 4: a continuum solution, convergence under resolution and time-step
refinement, finite Riemann–Cartan invariants, bounded constraint and
conservation residuals, regular center, regular boundary.  None exists.

Definition 5: null-expansion diagnostics through the turn, plus a demonstration
that the trapped region is not merely relabeled.  None exists.

Definition 6: a selected exterior and Einstein–Cartan junction with torsion and
surface spin data.  None is selected.

Definition 7: a global causal analysis or a topology-changing construction,
not just a local sign change.  None exists.

## 7. Trapped surface, apparent horizon, bounce, baby universe

These are not synonyms:

* **trapped surface**: both null expansions negative (future-trapped);
* **apparent horizon**: a marginal surface with a negative-expansion side,
  defined in a specified foliation;
* **bounce**: a turning point of a specified variable, with a sign change;
* **event horizon**: a global causal boundary, not a local trapped surface;
* **baby universe**: a separate expanding region connected through some
  geometry, which requires a global causal/topological statement.

A trapped region can contain a turning point.  An apparent horizon can move
or disappear without a baby universe.  A bounce of areal radius inside a black
hole is not evidence of a new universe.

## 8. Result

> Positive acceleration is necessary for a smooth homogeneous scale-factor
> bounce, but it is not a universal bounce definition.  In inhomogeneous
> spherical spacetime, areal-radius, volume and radial turns are distinct.
> Alternative definitions are not rescued by the Phase 9 analysis: they remain
> blocked by the absence of a dynamical solution, and none establishes
> untrapping, a completed interior, or a separate expanding region.
