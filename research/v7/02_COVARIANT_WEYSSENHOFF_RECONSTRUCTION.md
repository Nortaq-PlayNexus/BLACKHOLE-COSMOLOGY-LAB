# Phase 7 — covariant Weyssenhoff reconstruction

**Evidence key:** `[Q]` inspected source equation; `[T]` algebraic
transformation; `[I]` independent derivation/check; `[C]` additional
conditional closure assumption; `[U]` unresolved.

## 1. Fixed convention

The project keeps the random-spin/Weyssenhoff branch audited in Phases 3–6:

```text
signature       (+---)
kappa           8*pi*G/c^4
u^a u_a         1
s_ab u^b        0
s^2             (1/2) s_ab s^ab
s^2             (hbar*c*n_f)^2/8
q               kappa*s^2/4
                = kappa*(hbar*c)^2*n_f^2/32
rho_eff        rho-q
p_eff          p-q
```

The calculation below uses a density-level spin bivector. A specific-spin
description is obtained by dividing by the number density; the transport
law then loses the volume-dilution term.

The Dirac-spinor reduction with `p_eff=p+q` and a different coefficient is a
separate matter action. It is not a permissible replacement for the selected
Weyssenhoff coefficient.

## 2. Minimal Einstein–Cartan equations

For a metric-compatible connection,

```text
tilde-Gamma^a_bc = Gamma^a_bc[LC] + K^a_bc.
```

The Cartan equation is algebraic in torsion. In the index convention used by
Popławski it has the form

```text
S^j_(ik) - S_i delta^j_k + S_k delta^j_i
    = -(kappa/2) s^j_(ik).                         [Q]
```

The exact factor and sign are tied to the definition of torsion and
contortion. The important structural fact is independent of that
bookkeeping: for the minimal ECSK action the connection equation contains no
derivative of torsion. It can be solved algebraically for torsion and
substituted into the tetrad/metric equation:

```text
G_ab[LC] = kappa (T_ab + U_ab[s]).                  [T]
```

`U_ab` is quadratic in the spin source. Algebraic elimination therefore does
not remove the spin tensor from the matter problem. The unsolved spin
orientation, its derivatives in the material stress, and its transport
equation remain.

## 3. Weyssenhoff ansatz

The continuous spin current is postulated as

```text
tau^a_bc = u^a s_bc,                                [Q]
s_bc = -s_cb,
s_bc u^c = 0.                                      [Q]
```

The last line is the Frenkel condition. Introduce the spatial projector

```text
P^a_b = delta^a_b - u^a u_b,
h_ab  = g_ab - u_a u_b,
gamma^ab = u^a u^b - g^ab = -h^ab.
```

`h_ab` is negative definite on the rest space for `(+---)`; `gamma^ab` is
the positive spatial contraction used below. The spin scalar is nonnegative
because both indices of a spatial bivector are raised with the negative
spatial metric.

## 4. Source equations and normalization boundary

Brechet, Hobson & Lasenby (BHL) give, in their own Weyssenhoff convention,

```text
T^s_mn =
    (rho_s+p_s) u_m u_n - p_s g_mn
  - 2 (g^rl+u^r u^l) nabla_r [u_(m S_n)l].          [Q]
```

Their Eq. (24) is quoted here to expose the derivative-spin term. Their
following 1+3 decomposition of this source makes the physical content
explicit:

```text
T^s_mn =
  (rho_s + 4 omega^l S_l) u_m u_n
  - p_s h_mn
  - 2 u_(m D^l S_n)l
  + 4 u_(m a^l S_n)l
  - 2 sigma_(m^l S_n)l
  + 2 omega_(m^l S_n)l.                             [Q]
```

Here `D` is the spatially projected derivative, `a` the fluid acceleration,
and `sigma` and `omega` the shear and vorticity. BHL write their scalar
spin correction as `rho_s=rho-kappa*S^2` and `p_s=p-kappa*S^2` in their
normalization. That coefficient is **not** substituted into this project.
For the selected random-spin reduction, the scalar base of the source is
instead

```text
rho_0 = rho-q,
p_0   = p-q,
q     = kappa*(hbar*c)^2*n_f^2/32.                  [T]
```

This source-level normalization separation prevents a coefficient from one
spin action being silently transferred to another.

## 5. Spin transport

BHL's effective antisymmetric spin equation is

```text
nabla_l (u^l S_mn)
  = 2 u^r u_[m nabla_|l| (u^l S_{r|n]}).             [Q]
```

The transport consequence is derived in
`03_SPIN_TRANSPORT_DERIVATION.md`. It is not equivalent to merely assuming
that the scalar `q(n_f)` relation holds.

## 6. Random-spin scalar reduction

The selected ensemble statements are

```text
<s_ab> = 0,
<s_ab s_cd> = isotropic spatial second moment,
s^2 = (hbar*c*n_f)^2/8.                              [Q/T]
```

For the second moment, isotropy means

```text
<s_ab s_cd>
  = (s^2/3) (h_ac h_bd - h_ad h_bc),                 [T]
```

with all indices spatial after projection. In a rest-frame orthonormal basis
this is equivalent to

```text
<sigma_i sigma_j> = (s^2/3) delta_ij,
s_ij = epsilon_ijk sigma_k.
```

The algebraic quadratic torsion term then has the selected scalar average

```text
<U_ab[s]>  ->  scalar correction
rho_0=rho-q,  p_0=p-q.                               [Q/T]
```

This is a second-moment statement. It does not set the BHL derivative terms
to zero unless an averaging/transport assumption is added.

## 7. What is established and what is not

| Statement | Classification | Reason |
|---|---|---|
| Minimal Cartan equation is algebraic in torsion | **SOURCE-SUPPORTED** | Primary ECSK equations |
| Weyssenhoff current and Frenkel condition | **SOURCE-SUPPORTED** | Popławski and BHL |
| Selected `q`, `rho_eff`, `p_eff` signs and coefficient | **VERIFIED for selected reduction** | Project source reconciliation and symbolic audit |
| Full material stress is necessarily a diagonal perfect fluid | **REJECTED** | BHL derivative terms contain flux/anisotropy |
| Density-level spin is transported by a separate tensor equation | **SOURCE-SUPPORTED** | BHL Eq. (29) |
| Isotropic ensemble average survives all radial evolution | **CONDITIONAL** | It follows only under the explicit common-flow and averaging hypotheses below |
| Generic boundary matching to vacuum is automatic | **REJECTED** | Torsion/spin jumps and surface data remain to be specified |

The covariant reconstruction therefore supports a reduced model, but does not
license a generic inhomogeneous Weyssenhoff solver.

