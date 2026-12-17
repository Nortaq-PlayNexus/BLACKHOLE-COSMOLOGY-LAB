# Phase 5 — horizon and causal-structure report

## 1. Local definitions

For the initial areal-radius slice define

```text
U = R_r/A
V = R_t/N
chi = U^2 - V^2.
```

The Misner–Sharp mass is defined by

```text
1 - 2*m_MS/R = chi.
```

With the selected future radial null normalization:

```text
theta_out = 2*(V+U)/R
theta_in  = 2*(V-U)/R.
```

The local apparent-horizon condition is `chi=0`. A future trapped sphere has
both expansions negative. The center is excluded from scalar expansion output
because its area is zero.

These formulas were independently checked by SymPy and by the Phase 5 tests.

## 2. Initial trapped-region result

`V5-EXP-012` and `V5-EXP-013` use the same smooth central-density and inward
velocity profile:

```text
density amplitude = 4.0
density width     = 0.60
velocity scale    = -0.50
```

The 401-point slice has:

```text
minimum chi             = -0.0461999502
maximum chi             =  1.0
future trapped samples  = 22
```

The sign change is a local initial-slice result. It demonstrates that the
constraint construction can produce an inhomogeneous geometry with a trapped
region under the declared reduced source.

## 3. What this does not show

The result does not locate or evolve an event horizon. It does not show that a
trapped region persists, forms dynamically, encloses a regular center, or
matches an exterior. It does not show that a spin correction causes or
prevents horizon formation. The profile and normalized parameters are
demonstrations, not astrophysical data.

An event horizon requires a global spacetime completion and the causal past of
future null infinity (or a specified alternative completion). A local
`chi=0` surface cannot be renamed an event horizon.

## 4. Bounce status

Phase 5 assigns no bounce classification. There is no time evolution, no
turning-point event, and no post-event expansion branch. The Phase 4
homogeneous bounce remains the independently reproduced result of its own
closed ODE and is not transferred to the inhomogeneous Phase 5 slice.
