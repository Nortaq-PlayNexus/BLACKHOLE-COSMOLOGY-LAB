# Phase 6 — covariant equation audit

**Gate outcome:** the gravitational Cartan equations are established, but the
selected inhomogeneous Weyssenhoff matter system is not closed.

## 1. Evidence labels

* **[Q]** quoted from an inspected source;
* **[T]** algebraic or geometric transformation;
* **[I]** independently derived or symbolically checked;
* **[C]** conditional consequence of the Phase 5 C1 closure;
* **[U]** unresolved and not used as a solver equation.

The full source catalogue is machine-readable in
`artifacts/source_register.json`.

## 2. Conventions

The project uses signature `(+---)`, metric compatibility, and

```text
kappa = 8*pi*G/c^4.
```

The normalized numerical checks set `G=c=hbar=1`. The Levi–Civita Riemann
convention is

```text
R^rho_sigma_mu_nu =
    d_mu Gamma^rho_nu_sigma - d_nu Gamma^rho_mu_sigma
  + Gamma^rho_mu_lambda Gamma^lambda_nu_sigma
  - Gamma^rho_nu_lambda Gamma^lambda_mu_sigma.
```

## 3. Einstein–Cartan field equations

For minimal ECSK theory, the connection decomposes into Levi–Civita
connection and contortion:

```text
tilde-Gamma = Gamma[LC] + K.
```

The Cartan equation is [Q]

```text
S^j_(ik) - S_i*delta^j_k + S_k*delta^j_i
    = -(kappa/2)*s^j_(ik).
```

**Source:** Popławski, arXiv:1111.4595v2, Eq. (1); Popławski,
arXiv:1410.3881v2, Section 2.

It is linear and algebraic in torsion. Therefore [T], for the minimal
action, torsion can be eliminated in favor of the spin source, giving

```text
G_LC = kappa*(T + U_spin).
```

Popławski, arXiv:1111.4595v2, Eq. (2), gives the general quadratic spin
correction. This establishes that torsion is not an additional propagating
vacuum wave in this selected minimal theory. It does **not** make the matter
spin tensor algebraically unnecessary: `U_spin` and the matter stress still
depend on the spin state and its allowed derivatives.

## 4. Weyssenhoff matter equations

The Weyssenhoff ansatz is [Q]

```text
s_(ijk) = s_(ij)*u_k,
s_(ij)*u^j = 0,
s^2 = (1/2)*s_(ij)*s^ij.
```

The second relation is the Frenkel condition. Sources:

* Popławski, arXiv:1111.4595v2, text after Eq. (10);
* Brechet, Hobson & Lasenby, arXiv:0706.2367v1, Eqs. (18)–(22).

The selected random-spin average is [Q/T]

```text
<s_(ij)> = 0,
<s_(ij) s_(kl)> = isotropic spatial second moment,
s^2 = (hbar*c*n_f)^2/8.
```

The audited project reduction is [Q/T]

```text
q        = kappa*s^2/4
         = kappa*(hbar*c)^2*n_f^2/32
rho_eff = rho - q
p_eff   = p - q.
```

Sources:

* Popławski, arXiv:1111.4595v2, text after Eq. (10);
* Popławski, arXiv:1410.3881v2, Section 3, Eqs. (4)–(9);
* Phase 3 independent derivation, `research/v3/02_INDEPENDENT_EC_DERIVATION.md`.

The coefficient and signs are not mixed with the distinct Dirac-spinor
reduction.

## 5. Full effective stress is not automatically diagonal

Brechet et al. give the Weyssenhoff effective stress in their conventions as
[Q]

```text
T^s_mn =
    (rho_s+p_s) u_m u_n - p_s g_mn
  - 2*(g^rl+u^r*u^l) nabla_r[u_(m S_n)l].
```

This is their Eq. (24), in the context of Sections 2–3 of
arXiv:0706.2367v1. The final term contains spatial spin derivatives and is
not, in general, a scalar perfect-fluid correction. It can contribute to
effective heat flux and anisotropic stresses.

This report uses the equation structurally. It does **not** import the
paper's normalization into the Phase 5 coefficient. The project convention
remains the negative-both random-spin/Weyssenhoff coefficient above.

## 6. Spin transport

Brechet et al. also give the effective antisymmetric spin equation [Q],
their Eq. (29):

```text
nabla_lambda(u^lambda S_mn)
  = 2*u^rho*u_[m*nabla_|lambda|(
        u^lambda S_{rho|nu]}).
```

This is an independent tensor equation in the cited Weyssenhoff variational
model. The Phase 5 scalar identities

```text
D_t(n_f) + n_f*Theta = 0,
D_t(q)   + 2*q*Theta = 0
```

do not by themselves prove that this tensor equation, its orientation
correlations, and its spatial derivative terms remain compatible with the
pointwise random-spin average in a radially inhomogeneous collapse.

## 7. Spherical metric equations

For the Phase 5 candidate metric

```text
ds^2 = N(t,r)^2 dt^2 - A(t,r)^2 dr^2 - R(t,r)^2 dOmega^2
```

define

```text
D_t = N^(-1) partial_t,
D_r = A^(-1) partial_r,
U = D_r R,
H_r = D_t A/A,
H_perp = D_t R/R,
a_r = D_r(log N).
```

The independently reconstructed Levi–Civita components are [I]

```text
G^t_t = (1-U^2)/R^2
        + H_perp^2 + 2*H_r*H_perp
        - 2*D_r(U)/R

G^r_r = (1-U^2)/R^2
        + 2*D_t(H_perp) + 3*H_perp^2
        - 2*a_r*U/R

G^theta_theta =
        D_t(H_perp) + D_t(H_r)
        + H_perp^2 + H_r^2 + H_r*H_perp
        - D_r(U)/R - D_r(a_r)
        - a_r^2 - a_r*U/R

G^t_r proportional to D_t(U) - a_r*R*H_perp.
```

These formulas pass the direct SymPy reconstruction in
`validation/independent_covariant_audit.py` and reproduce the homogeneous
closed-FLRW tensor.

## 8. Conservation identities

For a diagonal mixed source

```text
T^mu_nu = diag(rho, -p_r, -p_t, -p_t)
```

the independent divergence expansion gives [I]

```text
D_t(rho)
  + (rho+p_r)*H_r
  + 2*(rho+p_t)*H_perp = 0

D_r(p_r)
  + (rho+p_r)*a_r
  + 2*(p_r-p_t)*U/R = 0.
```

The isotropic, no-flux reduction is

```text
D_t(rho) + (rho+p)*(H_r+2*H_perp) = 0
D_r(p) + (rho+p)*a_r = 0.
```

These are identities for the assumed source form. They do not show that the
full Weyssenhoff source has `p_r=p_t` or zero heat flux.

## 9. Audit disposition

| Item | Classification | Reason |
|---|---|---|
| Cartan algebraic equation | **VERIFIED** | Quoted and independently algebraically interpreted |
| Torsion elimination in minimal ECSK | **SUPPORTED** | Valid for selected action, subject to matter variation |
| Weyssenhoff/Frenkel ansatz | **SUPPORTED** | Source-backed ansatz |
| Random-spin coefficient/sign | **VERIFIED** for selected reduction | Phase 3 source reconciliation and symbolic checks |
| Full Weyssenhoff effective stress | **SUPPORTED** | Source contains derivative spin terms |
| Spin transport | **SUPPORTED** as a source equation | Not reduced to Phase 5 C1 dynamics |
| Inhomogeneous radial matter closure | **UNRESOLVED** | No compatible complete reduction selected |
| Selected radial principal symbol | **UNRESOLVED** | No closed matter system |

The hard gate consequently returns **NO-GO**.
