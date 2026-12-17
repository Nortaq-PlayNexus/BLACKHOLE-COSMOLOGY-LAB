# Phase 9 — curvature and singularity analysis

## 1. Question

Can singularity avoidance be established without assuming a homogeneous
bounce?

No.  Phase 9 can establish local necessary conditions, but it has no spacetime
history to test them against.  A finite numerical variable, a turning point, or
one finite curvature scalar is not singularity avoidance.

## 2. Homogeneous FLRW invariants

For the closed homogeneous reference, the Phase 4 Levi-Civita expressions are,
in the project convention,

```text
R_LC = -6*(a_ddot/a + (a_dot^2+1)/a^2)
K_LC = 12*((a_ddot/a)^2 + ((a_dot^2+1)/a^2)^2).
```

At a turning point `H=0`, the constraint gives `1/a^2=(kappa/3)*rho_eff`, and
the acceleration identity gives `a_ddot/a=-(kappa/6)*(rho_eff+3*p_eff)`.
Therefore

```text
R_LC = kappa*(3*p_eff-rho_eff)
K_LC = (kappa^2/3)*(rho_eff+3*p_eff)^2
       + 4*kappa^2*rho_eff^2/3.
```

Both are finite whenever the source variables are finite and `a>0`.  This is an
instantaneous necessary condition only.  It says nothing about whether the
solution exists on both sides of the turn or whether other invariants diverge.

At the positive-acceleration threshold (closed turn):

```text
rho_eff = 3*(1-w)*rho/4
p_eff   = (w-1)*rho/4
R_LC    = 3*kappa*rho*(w-1)/2
K_LC    = 3*kappa^2*rho^2*(1-w)^2/4.
```

At a flat turn `x=1`:

```text
rho_eff = 0
p_eff   = (w-1)*rho
R_LC    = 3*kappa*rho*(w-1)
K_LC    = 3*kappa^2*rho^2*(w-1)^2.
```

For radiation both are finite at the formal turn, even though the acoustic
speed there is `7/3`.  Finite curvature at one point does not make the matter
model causal.

## 3. Riemann–Cartan versus Levi-Civita invariants

The expressions above are Levi-Civita scalars.  In Einstein–Cartan theory the
full curvature includes torsion.  The spin density enters the torsion, and
quadratic curvature invariants can contain spin-density terms.  A complete
Riemann–Cartan invariant audit would need:

* the contortion as a function of the spin tensor;
* the full Riemann–Cartan curvature;
* the torsion scalar and parity-odd invariants;
* a solution for the spin orientation and magnitude;
* a check that all invariants remain bounded through the turn and at the
  center.

The selected scalar reduction supplies only `q` and the isotropic second
moment.  It does not supply the full spin tensor.  The full invariant audit is
therefore **BLOCKED**.

## 4. Inhomogeneous curvature

Even if the local density and pressure are finite, an inhomogeneous spherical solution can have divergent shear, Weyl curvature, radial derivatives, or expansion scalars.  The LTB-like geometry has two independent expansion rates and a shear.  A regular bounce must control:

```text
H_r, H_perp, Theta,
shear,
Weyl/Ricci invariants,
radial gradients of rho and p,
center limits,
```

not just `rho`.

No inhomogeneous solution exists in the project, so these checks cannot be run.

## 5. Expansion scalars and shear

For the spherical flow:

```text
Theta = H_r+2*H_perp
```

and the shear has two independent pieces.  A volume turn `Theta=0` does not
force `H_perp=0` or `H_r=0`.  A turn of one expansion can coexist with a
diverging shear.  A Raychaudhuri-style analysis would require the full
Einstein–Cartan source, the spin tensor, and the constraint data.

A bounded expansion at one instant is not a bounded curvature.  Conversely, a
curvature singularity can form with finite expansions in a caustic.

## 6. Center regularity

For a smooth center in an areal chart:

```text
R(t,r) = R1(t)*r + O(r^3)
A(t,r) = A0(t) + O(r^2)
N(t,r) = N0(t) + O(r^2)
U      = 1 + O(r^2)
Q      = O(r)
p_r-p_t = O(r^2).
```

The transverse expansion is

```text
H_perp = D_t R/R = R1_dot/R1 + O(r^2).
```

A central areal turn requires

```text
R1>0,   R1_dot=0,   R1_ddot>0
```

for a minimum.  If `R1=0`, the center is a caustic and the chart breaks down;
the areal radius vanishes for all times at `r=0`, so `R=0` itself is not a
bounce condition.

The spin ensemble must also approach an isotropic Cartesian limit at the
center; a nonzero preferred radial polarization is not regular.  The scalar
`q(n_f)` does not supply that condition.

## 7. What would count as singularity avoidance?

At minimum:

1. a continuum solution through the claimed transition;
2. finite Riemann–Cartan curvature invariants on both sides;
3. bounded constraint and conservation residuals;
4. regular center and boundary;
5. a well-defined continuation with no distributional source;
6. stability under radial and temporal refinement;
7. a statement of what happens to trapped surfaces and causal structure.

None is available.  The Phase 9 inequality result actually makes the selected homogeneous bounce non-hyperbolic, so it is not a viable singularity-avoidance mechanism even before full curvature analysis.

## 8. Result

> Local FLRW curvature at a turning point can be finite, but that is necessary
> and not sufficient for singularity avoidance.  The full Riemann–Cartan
> invariants, inhomogeneous shear, center regularity through a turn and global
> continuation are not established.  The question is **BLOCKED** by the
> absence of a dynamical solution, not answered positively by finite local
> expressions.
