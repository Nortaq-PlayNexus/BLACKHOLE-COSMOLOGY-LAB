# Phase 7 — well-posedness and boundary analysis

## 1. Geometric theorem versus matter closure

Luz and Mena establish a local Einstein–Cartan initial-value result for
sufficiently regular matter prescribed as part of the formulation. That result
supports the geometric distinction:

```text
prescribed regular matter  !=  an automatically closed Weyssenhoff ensemble.
```

After minimal Cartan elimination, the selected model still needs a regular
stress and a regular spin/number evolution law. The theorem is not a
substitute for those equations.

## 2. Local reduced-model principal symbol

For Model B, use a local inertial frame and variables

```text
X=(delta n_f, delta rho, delta v).
```

With `p=w rho`, `q=alpha n_f^2`, and

```text
W = rho_eff+p_eff
  = (1+w)rho-2q,
```

the principal part of number, effective-energy, and radial-momentum
conservation is

```text
M_t partial_t X + M_x partial_x X = lower order,

M_t = [[1,       0, 0],
       [-2alpha n, 1, 0],
       [0,        0, W]],

M_x = [[0, 0, n],
       [0, 0, W],
       [-2alpha n, w, 0]].                           (1)
```

The independent symbolic result is

```text
det(M_x-lambda M_t)
 = lambda[-lambda^2 W+w(1+w)rho-2q].                 (2)
```

The advected mode is `lambda=0`; the two acoustic/matter modes have

```text
c_spin^2 =
   [w(1+w)rho-2q]/[(1+w)rho-2q].                    (3)
```

The GR limit is `c_spin^2=w`.

## 3. Necessary local domain

A standard physical domain for the reduced matter block requires

```text
W != 0,
0 <= c_spin^2 <= 1.                                 (4)
```

For `0<=w<=1`, `rho>0`, and `W>0`, sufficient simple inequalities are

```text
q < (1+w)rho/2,
q <= w(1+w)rho/2.                                   (5)
```

The second is the sound-speed reality bound. In particular, positive spin
correction with `w=0` makes this specific barotropic reduced block lose
hyperbolicity; the model cannot silently use dust there. Other
thermodynamic closures may have different characteristics and require a
fresh derivation.

Equation (3) is only a matter-block calculation. A full local well-posedness
proof must also select a gauge-fixed Einstein system, verify regular
constraint data, control the center, and establish the boundary conditions.

## 4. Full Weyssenhoff principal symbol

For Model A, the derivative stress contains spatial derivatives of `S_ab`
and couples to acceleration and shear. The spin equation supplies transport
relations, but the complete spherical reduction must determine:

```text
spin orientation variables,
spin-gradient variables,
rho, p, n_f,
u^a and metric variables,
constraint and gauge variables.
```

No closed first-order principal matrix for that set has been selected or
verified. The scalar symbol in (1) cannot be presented as the symbol of
Model A.

## 5. Center conditions

At a regular spherical center:

```text
R ~ R_1(t) r,
A = A_0(t)+O(r^2),
N = N_0(t)+O(r^2),
U=1+O(r^2),
Q=O(r),
p_r-p_t=O(r^2).                                    (6)
```

The spin ensemble also needs a smooth radial limit. A radial preferred
direction becomes undefined at the center, so a nonzero regular mean radial
polarization or anisotropic covariance must approach an isotropic Cartesian
limit. This is an additional regularity condition, not supplied by
`q(n_f)`.

## 6. Material boundary

For a comoving boundary `r=r_b`, the conditional statistical model can impose

```text
N^a b_a=0,
J^a_bc b_a=0,                                       (7)
```

and require regular effective normal stress. If the exterior is vacuum, a
no-shell match also needs the induced metric and the appropriate
Riemann–Cartan extrinsic/torsion data to satisfy the selected junction
formalism. Depending on the torsion jump, a surface spin source may be
required.

For a non-comoving boundary, the incoming spin distribution and particle
flux must be specified. A scalar pressure condition alone is insufficient.
Khakshournia–Mansouri and Bressange illustrate distinct junction frameworks;
neither is adopted silently here.

## 7. Gate result

| Gate | Full Model A | Conditional Model B |
|---|---|---|
| matter equations closed | no | yes, under declared assumptions |
| local matter symbol | unavailable | equation (3) |
| causal domain | unavailable | conditions (4)–(5) |
| center data | incomplete | can be declared, not evolved here |
| exterior/junction | unresolved | still conditional |
| solver authorization | **no** | **not in Phase 7** |

Theoretical closure has advanced from the Phase 6 blanket unresolved status
to a conditional reduced model. Boundary compatibility and a complete
gauge-fixed Einstein initial-value formulation remain necessary before any
collapse solver.

