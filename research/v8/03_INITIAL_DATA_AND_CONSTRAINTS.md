# Phase 8 — initial data and constraints

## 1. Initial-data policy

No arbitrary profile is evolved in Phase 8. Initial data are specified only
as gate-test families because the coupled evolution system did not pass.
The families below are not numerical results.

On an initial slice, the Phase 5 areal gauge may be used locally:

```text
R(t0,r)=r,
V(r)=D_t(R)(t0,r),
U=R_r/A,
H_perp=V/r,
H_r=V_r
```

where the last relation uses the zero-flux mixed constraint in the declared
comoving slice construction.

With `z=U^2`, the Hamiltonian constraint is

```text
(r*z)_r =
  1 + r^2 * [(V/r)^2 + 2*V_r*V/r - kappa*rho_eff].
```

The regular center condition is `z(0)=1`. A nonpositive or nonfinite `z` is a
chart/initial-data failure, not a curvature singularity.

For the conditional isotropic source, the lapse gradient is

```text
a_r = -D_r(p_eff)/(rho_eff+p_eff),
```

and `rho_eff+p_eff=0` with a nonzero pressure gradient is a declared closure
boundary, not a value to be crossed by clipping.

## 2. Controlled families

### V8-EXP-001 — homogeneous reference (A)

Use the closed FLRW specialization

```text
N=1,
A=a(t),
R=a(t)*sin(r),
p=rho/3,
rho proportional to a^-4,
n_f proportional to a^-3.
```

The Phase 4 homogeneous ODE and its constraint are reconstructed
analytically. No Phase 8 radial trajectory is claimed.

### V8-EXP-002 — zero-spin GR control (D)

Set `n_f=0`, hence `q=0`. The source reduces to the declared raw perfect
fluid and the matter symbol gives `c^2=w`. This is a symbolic limit only; no
inhomogeneous GR collapse is evolved in this phase.

### V8-EXP-003 — weak radial inhomogeneity (B)

Use smooth even central profiles such as

```text
rho(r)=rho0*(1+epsilon*exp(-(r/L)^2)),
n_f(r)=n0*(1+epsilon_n*exp(-(r/L_n)^2)),
V(r)=V2*r^2+O(r^4)
```

with a constraint-built `A` on the initial slice. The profile is admissible
only if the central parity, positivity, hyperbolicity domain, and radial
constraint residual pass. It is blocked from time evolution.

### V8-EXP-004 — stronger regular inhomogeneity (C)

Use the same even/regular structure with larger amplitudes, while rejecting
any profile that crosses `W=0`, loses `c_spin^2` reality, makes `z<=0`, or
violates the center conditions. It is blocked from time evolution.

### V8-EXP-005 — spin-strength sensitivity (E)

Vary `alpha*n_f^2/rho` analytically while holding the raw EOS fixed. The
matter symbol and bounce threshold are compared. This exposes a causal-domain
obstruction before any trajectory is generated.

## 3. Regular center

Smooth spherical scalars require even radial expansions:

```text
N=N0+N2*r^2+O(r^4),
A=A0+A2*r^2+O(r^4),
rho=rho0+rho2*r^2+O(r^4),
n_f=n0+n2*r^2+O(r^4).
```

With radial normalization `A0=1`, a smooth areal radius has

```text
R=R1(t)*r+R3(t)*r^3+O(r^5),
U=1+O(r^2).
```

A regular radial flux has `Q=O(r)`, and smooth anisotropy has
`p_r-p_t=O(r^2)`. These are necessary conditions, not dynamically verified
conditions.

## 4. Outer boundary

The candidate material wall `r=r_b` would need one of:

1. a comoving no-flux wall with compatible spin current;
2. a smooth density tail with controlled incoming characteristics;
3. an explicitly solved shell carrying stress and surface spin;
4. a specified nonvacuum/radiating exterior.

No choice is made silently. The finite Phase 5 diagnostic surface is not
promoted to a physical boundary.

## 5. Constraint conclusion

The Phase 5 initial-data formulas are useful for constructing and auditing an
initial slice. They do not provide time evolution or constraint propagation.
Consequently no Phase 8 family is reported as a completed collapse
experiment.
