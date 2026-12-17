# Phase 4 — geometry, surface, and horizon report

**Result:** homogeneous interior geometry `PASS WITH LIMITATIONS`; finite
surface matching `UNRESOLVED`; event horizon `NOT IMPLEMENTED`.

## 1. Geometry actually implemented

The source Tolman variables reduce under

```text
f(R) = -sin(R)^2
r(tau,R) = a(tau)*sin(R)
```

to

```text
ds^2 = c^2 d tau^2
       - a(tau)^2[dR^2 + sin(R)^2 dOmega^2].
```

This is mathematically the closed FLRW metric on the selected homogeneous
patch. It is not a general inhomogeneous Tolman solution. The engine uses
`0 <= R < pi/2`, where `r_R=a*cos(R)>0` and the Tolman radial first integral
is regular:

```text
e^lambda = r_R^2/(1+f) = a^2.
```

The full 3-sphere has a second pole and requires more than this single
monotonic radial chart.

## 2. Center regularity

At `R=0`:

```text
r=0
r_R=a
proper radial distance=aR
r/(aR) -> 1
g_RR=-a^2
```

The scalar spatial curvature is

```text
^(3)R = 6/a^2.
```

For every positive finite `a` in the numerical model, these quantities are
finite and the center has no conical defect in this coordinate test.
Curvature scalars are computed from the metric's Levi–Civita connection:

```text
R_LC = -6*(ddot(a)/a + (dot(a)^2+1)/a^2)
K_LC = 12*((ddot(a)/a)^2 + ((dot(a)^2+1)/a^2)^2).
```

No full Riemann–Cartan curvature invariant is claimed.

## 3. Areal radius and proper surface data

For a comoving surface `R=R_surface`:

```text
r_surface = a*sin(R_surface)
ell_surface = a*R_surface
dot(r_surface) = dot(a)*sin(R_surface).
```

The default `R_surface=pi/4` gives, at `a=1`:

```text
r_surface = 0.7071067812
ell_surface = 0.7853981634.
```

The engine reports radial metric coefficient, areal-radius derivative, source
values, surface velocity, and curvature along the trajectory. It does not
interpret this diagnostic boundary as a physical star surface automatically.

## 4. Misner–Sharp mass

In geometrized units the implemented spherical definition is

```text
1 - 2*m_MS/r = -g^ab*r_a*r_b.
```

For this metric:

```text
g^ab*r_a*r_b = dot(a)^2*sin(R)^2 - cos(R)^2
2*m_MS/r = (1+dot(a)^2)*sin(R)^2.
```

The independent derivation and the geometry tests reproduce this identity.
It is an interior quasi-local mass diagnostic; it is not an exterior
Schwarzschild mass assignment.

## 5. Local null expansions and apparent horizons

With the chosen future radial null normalization:

```text
theta_out = 2*(dot(a)*sin(R)+cos(R))/r
theta_in  = 2*(dot(a)*sin(R)-cos(R))/r.
```

The local apparent-horizon indicator is

```text
g^ab*r_a*r_b = 0
```

or equivalently `2*m_MS/r=1`. A future trapped sphere has both expansion
signs negative in the selected patch.

In `V4-EXP-011`, the moderate-spin surface indicator ranges from `-0.5` to
`0.5124983988`, crosses zero, and has 256 sampled future-trapped points.
This is a local interior diagnostic and is reported
`PASS_WITH_LIMITATIONS`.

An event horizon is a global causal object. The prototype has no exterior,
global null integration, or causal completion, so event-horizon status is
`NOT IMPLEMENTED`.

## 6. Finite-surface boundary problem

At the default initial surface, the moderate-spin effective pressure is
approximately

```text
p_eff = 0.0318309886
```

and is not zero. The raw pressure is also nonzero. The model does not provide
a vanishing-pressure boundary, surface flux law, thin-shell stress tensor, or
Einstein–Cartan spin-current jump condition.

Consequently:

```text
interior surface diagnostics = PASS_WITH_LIMITATIONS
vacuum exterior matching      = UNRESOLVED
thin-shell model              = NOT SPECIFIED
Riemann-Cartan junction       = NOT IMPLEMENTED
```

The Phase 4 result must not be described as a matched black-hole collapse.
The source's mass and horizon relations are not silently promoted to a
junction derivation.

## 7. Geometry conclusion

The implemented radial geometry is a valid homogeneous closed FLRW/Tolman
specialization over its one-patch domain. It supports local areal-radius,
quasi-local mass, null-expansion, and apparent-horizon calculations. It does
not establish an exterior, a global event horizon, or a regular
black-hole-origin spacetime.
