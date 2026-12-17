# Phase 4 — source and convention register

This register records what is quoted, what is transformed, and what is
independently derived. The source equations are treated as evidence, not as
instructions. The Phase 3 reconciliation remains the authority for keeping
the random-spin-fluid and Dirac-spinor branches separate.

## 1. Primary sources

| ID | Source | Inspected equations/content | Role in Phase 4 |
|---|---|---|---|
| `S1` | N. Popławski, *Gravitational collapse of a fluid with torsion into a universe in a black hole*, arXiv:2008.02136v2, <https://arxiv.org/html/2008.02136v2> | Eq. (1) negative-both effective spin-fluid source; eqs. (2)–(14) Tolman metric and field equations; eqs. (21), (25)–(30) closed homogeneous specialization | Primary geometry and reduced-equation source |
| `S2` | N. Popławski, *Cosmology with torsion: An alternative to cosmic inflation*, arXiv:1410.3881v2, <https://arxiv.org/html/1410.3881v2> | Random-spin-fluid reduction, spin average, effective density/pressure, FLRW equations | Independent source cross-check for the selected branch |
| `S3` | N. Popławski, *Nonsingular big bounce in the Einstein-Cartan theory*, arXiv:1111.4595v2, <https://arxiv.org/html/1111.4595v2> | Cartan equation and distinction between spin-fluid and Dirac-spinor reductions | Convention boundary |
| `S4` | F. W. Hehl, P. von der Heyde & G. D. Kerlick, *General relativity with spin and torsion and its deviations from Einstein's theory*, Phys. Rev. D 10, 1066 (1974), DOI <https://doi.org/10.1103/PhysRevD.10.1066> | Foundational random-spin fluid result cited by the modern sources | Historical provenance; not silently presented as re-derived from the paper here |
| `S5` | Phase 3 source reconciliation, `research/v3/01_SOURCE_CONVENTION_RECONCILIATION.md` | Explicit separation of random-spin-fluid and Dirac branches | Project convention authority |
| `S6` | Phase 3 independent derivation, `research/v3/02_INDEPENDENT_EC_DERIVATION.md` | Cartan-to-effective-source algebra and flat-limit checks | Project derivation cross-check |

## 2. Source equations used

### `S1` geometry

**[Q]** Popławski 2021 eq. (2) uses

```text
ds^2 = exp(nu)c^2 d tau^2
       - exp(lambda)dR^2
       - exp(mu)dOmega^2.
```

For homogeneous pressure, the source sets `nu=0` and
`r=exp(mu/2)`, giving eq. (6):

```text
ds^2 = c^2 d tau^2 - exp(lambda)dR^2 - r^2 dOmega^2.
```

Its eq. (7) supplies the `00`, radial-pressure, angular-pressure, and
off-diagonal equations. Eq. (8) supplies

```text
exp(lambda) = r_R^2/(1+f(R)).
```

The homogeneous ansatz in eq. (25) is

```text
f(R) = -sin(R)^2
r(tau,R) = a(tau) sin(R).
```

Substitution gives eq. (29):

```text
dot(a)^2 + 1
 = (kappa/3)*(h_star*T^4 - alpha*h_nf^2*T^6)*a^2.
```

The source's eq. (28) gives `a*T=a0*T0` under its no-production
ultrarelativistic closure, and eq. (30) is the resulting `a^-2`/`a^-4`
equation. Eq. (21) explicitly identifies the resulting metric as closed
FLRW for the finite sphere.

**[T/I]** The Phase 4 engine replaces
`h_star*T^4` by a reference raw density `rho_ref*(a/a_ref)^-4` and
`alpha*h_nf^2*T^6` by `q_ref*(a/a_ref)^-6`. This is algebraically the same
no-production closure, without assigning an SI temperature.

### `S1` boundary and horizon content

**[Q]** Equations (12)–(14) relate the surface mass, Schwarzschild radius,
initial radius, and `f(R_surface)` for the source's collapse construction.
The source later describes an event-horizon criterion for its sphere.

**[I]** Phase 4 does not implement those equations as an exterior match.
They are not a derivation of Riemann–Cartan junction conditions. The engine
therefore implements only local areal-radius, Misner–Sharp, null-expansion,
and apparent-horizon diagnostics. Event horizons are `NOT IMPLEMENTED`.

## 3. Convention selected

The selected branch is the random-spin/Weyssenhoff fluid:

```text
rho_eff = rho - q
p_eff = p - q
s^2 = (hbar*c*n_f)^2/8
q = kappa*s^2/4
  = kappa*(hbar*c)^2*n_f^2/32.
```

The source equation of state is radiation, `p=rho/3`, and the Phase 4
closure is

```text
rho proportional to a^-4
n_f proportional to a^-3
q proportional to a^-6.
```

This branch is used because it is the explicit convention in `S1` eq. (1)
and the branch preserved by Phase 3.

## 4. Explicitly excluded convention

The minimally coupled Dirac-spinor branch is not mixed into this prototype:

```text
rho_eff = rho - q_D
p_eff = p + q_D
q_D = 9*kappa*(hbar*c)^2*n_f^2/16.
```

Phase 3 established that copying this pressure sign while retaining the
random-spin-fluid component laws leaves a `6*H*q_D` conservation residual.
No Dirac thermodynamic closure is implemented in Phase 4.

## 5. Independent derivation register

The following are not merely copied source equations:

* the closed metric component substitution;
* the mixed Einstein-tensor components;
* the acceleration equation from the constraint and conservation;
* exact constraint preservation;
* turning-point polynomial and acceleration test;
* center regularity limits;
* Misner–Sharp expression;
* radial null expansions;
* Levi–Civita curvature scalars.

They are derived in `01_EQUATION_DERIVATION.md` and checked by
`independent_closed_ec_derivation.py`, which must not import `core` or the
Phase 4 engine.

## 6. Unresolved provenance and scope

The register does not resolve:

* whether a particular action-level ensemble average uniquely selects the
  Weyssenhoff coefficient for every state;
* a finite-surface spin-current boundary condition;
* an exterior compatible with nonzero homogeneous pressure;
* global causal completion;
* inhomogeneous or rotating collapse.

These are preserved as unresolved rather than filled by an unstated
assumption.
