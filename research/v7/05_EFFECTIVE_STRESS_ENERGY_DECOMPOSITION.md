# Phase 7 — effective stress-energy decomposition

## 1. Spherical 1+3 decomposition

Let `u^a` be the matter four-velocity and let `e^a` be the outward unit
radial spacelike vector:

```text
u^a u_a=1,
e^a e_a=-1,
u^a e_a=0.
```

Use

```text
h_ab = g_ab-u_a u_b
```

and decompose any symmetric effective source as

```text
T_ab =
    rho u_a u_b
  - p h_ab
  + 2 u_(a q_b)
  + pi_ab,                                           (1)

u^a q_a=0,
u^a pi_ab=0,
pi^a_a=0.
```

For spherical symmetry,

```text
q_a = Q e_a,
p   = (p_r+2 p_t)/3,
pi_ab = (p_r-p_t)(e_a e_b+h_ab/3).                  (2)
```

The sign convention is such that `Q>0` gives an outward coordinate energy
flux, with

```text
T^t_r=-A Q/N,
T^r_t= N Q/A
```

in the metric chart below.

## 2. Spin contribution before averaging

BHL's covariant decomposition of their Weyssenhoff source is

```text
T^S_ab =
  (rho_s+4 omega^c S_c)u_a u_b
  - p_s h_ab
  - 2 u_(a D^c S_b)c
  + 4 u_(a a^c S_b)c
  - 2 sigma_(a^c S_b)c
  + 2 omega_(a^c S_b)c.                              (3)
```

This is quoted structurally from the BHL 1+3 decomposition that follows their
Eq. (24).
Their scalar normalization is kept separate from the project coefficient.
For the selected project branch, replace only the scalar base by

```text
rho_s -> rho-q,
p_s   -> p-q,
q     = kappa*(hbar*c)^2*n_f^2/32.                  (4)
```

The source-level spin terms in (3) then imply the following schematic
decomposition:

```text
rho_full = rho-q + 4 omega^a S_a + delta_rho_other,
Q_full   = e^a[-D^c S_ac+2 a^c S_ac] + delta_Q_other,
pi_full  = [-2 sigma_(a^c S_b)c
             +2 omega_(a^c S_b)c]_STF
           + delta_pi_other.                        (5)
```

`delta_*_other` denotes terms that depend on the precise action,
pseudogauge, and index normalization. They are not set to zero by geometry.
In a hypersurface-orthogonal spherical flow `omega_ab=0`, but radial
acceleration, shear, and spatial spin divergence remain available.

## 3. Ensemble-mean source

Under the explicit statistical assumptions

```text
<S_ab>=0,
<S_ab S_cd>=(s^2/3)(h_ac h_bd-h_ad h_bc),
<D_a S_bc>=D_a<S_bc>,
```

the linear derivative terms in (3) have zero ensemble mean. The quadratic
Cartan term has the selected scalar mean. The conditional ensemble source is
therefore

```text
<T_ab> =
    (rho-q)u_a u_b
  - (p-q)h_ab,                                      (6)

rho_eff = rho-q,
p_eff   = p-q,
Q_eff   = 0,
p_r_eff = p_t_eff = p-q.                            (7)
```

Equation (6) is a model reduction, not an identity for each spin
realization. If the mean, correlation, or commuting-average hypotheses fail,
the correct source has independent `rho`, `p_r`, `p_t`, and `Q`.

## 4. General source equations in the spherical chart

Take

```text
ds^2=N(t,r)^2 dt^2-A(t,r)^2 dr^2-R(t,r)^2 dOmega^2
```

and define

```text
D_t=N^(-1) partial_t,       D_r=A^(-1) partial_r,
U=D_r R,                    H_r=D_t A/A,
H_perp=D_t R/R,             a_r=D_r(log N).
```

For the general source

```text
T^a_b =
[[ rho, -A Q/N, 0, 0],
 [ N Q/A, -p_r, 0, 0],
 [ 0, 0, -p_t, 0],
 [ 0, 0, 0, -p_t]],                                   (8)
```

the independent divergence calculation gives

```text
D_t(rho)
 +(rho+p_r)H_r
 +2(rho+p_t)H_perp
 +D_r(Q)
 +2Q(U/R+a_r) = 0,                                  (9)
```

and

```text
D_t(Q)
 +2Q(H_r+H_perp)
 +D_r(p_r)
 +(rho+p_r)a_r
 +2(p_r-p_t)U/R = 0.                                (10)
```

The angular divergence equations vanish identically after imposing
spherical symmetry. The independent SymPy audit verifies (9)–(10) directly
from the Christoffel symbols.

The corresponding metric equations are

```text
G^t_t       = kappa*rho,
G^r_r       = -kappa*p_r,
G^theta_theta = G^phi_phi = -kappa*p_t,
G^t_r       = -kappa*A*Q/N.                          (11)
```

Thus the mixed geometric constraint is no longer the zero-flux constraint
when `Q` is present.

## 5. Center behavior

For a smooth regular center in an areal-radius chart,

```text
R(t,r)=R_1(t)r+O(r^3),
A(t,r)=A_0(t)+O(r^2),
N(t,r)=N_0(t)+O(r^2),
U=1+O(r^2)                                           (12)
```

after the radial normalization is fixed. A regular radial heat-flux vector
must satisfy `Q=O(r)`. Smooth spherical stresses require
`p_r-p_t=O(r^2)` (or the corresponding Cartesian smoothness condition).
These are center data, not consequences of the scalar `q(n_f)` equation.

## 6. Stress-energy conclusion

The full Weyssenhoff source has enough tensor structure to generate heat
flux and anisotropic stress. The scalar random-spin source is a consistent
ensemble mean only after the transport and averaging hypotheses are
declared. A solver using `Q=0` and `p_r=p_t` without those hypotheses would
be a phenomenological surrogate, not a reconstruction.

