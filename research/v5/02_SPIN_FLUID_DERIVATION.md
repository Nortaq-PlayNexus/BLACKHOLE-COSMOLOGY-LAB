# Phase 5 — random-spin/Weyssenhoff matter derivation

**Status:** the selected homogeneous convention is retained; its local
inhomogeneous isotropic extension is a declared reduced closure, not a
complete action-level derivation.

## 1. Convention boundary

Phase 3 independently separated two source branches. Phase 5 uses only the
random-spin/Weyssenhoff branch:

```text
rho_eff = rho - q
p_eff   = p   - q
q       = kappa*s^2/4
```

For the cited unpolarized fermion average:

```text
s^2 = (hbar*c*n_f)^2/8
q   = kappa*(hbar*c)^2*n_f^2/32.
```

The Dirac-spinor branch with `p_eff=p+q` and coefficient
`9*kappa*(hbar*c)^2/16` is not a parameter option in this phase. It has a
different spin tensor and thermodynamic closure.

Primary project sources are the Phase 3 reports and the inspected sources:

* Popławski, arXiv:1111.4595v2, Cartan equation and spin reductions;
* Popławski, arXiv:1410.3881v2, random-spin-fluid equations;
* Popławski, arXiv:2008.02136v2, Tolman reduction;
* Hehl, von der Heyde & Kerlick, Phys. Rev. D 10 (1974), foundational
  spin-fluid reference.

## 2. Cartan equation and spin tensor

With metric compatibility, the connection decomposes as

```text
Gamma^rho_mu_nu = Gamma^rho_mu_nu[LC] + K^rho_mu_nu
```

and the algebraic Cartan equation has the project convention form

```text
S^j_(ik) - S_i*delta^j_k + S_k*delta^j_i
    = -(kappa/2)*s^j_(ik).
```

The Weyssenhoff ansatz is

```text
s_(ijk) = s_(ij)*u_k,
s_(ij)*u^j = 0,
s^2 = (1/2)*s_(ij)*s^ij.
```

The second equation is a Frenkel-type constraint. It makes the microscopic
spin spatial in the local fluid frame. It does not specify how spin
orientations correlate across neighboring shells.

Torsion is algebraically sourced in minimal ECSK theory. It is not an
independent propagating field in this action. Eliminating it produces a
stress correction quadratic in spin plus a term linear in spin derivatives.
The exact tensor normalization depends on the chosen spin action and
averaging prescription.

## 3. Local random-spin average

The Phase 3 reduction uses the following local ensemble statement:

```text
<s_(ij)> = 0
<s_(ij) s_(kl)> is isotropic in the spatial fluid subspace.
```

Under that statement the term linear in the spin tensor averages to zero and
the quadratic term reduces to a scalar correction:

```text
rho_eff = rho - q
p_eff   = p   - q.
```

For Phase 5 this is promoted only to the following **C1 closure**:

> At every accepted initial radius, the local ensemble is unpolarized,
> isotropic, and has no unresolved spin-gradient correlation. The averaged
> effective source is therefore a perfect fluid with a scalar `q(r)`.

The C1 closure is stronger than spherical symmetry. Spherical symmetry alone
allows radial/tangential stress differences and heat flux. If the spin
ensemble does not satisfy C1, the current engine is not applicable.

## 4. Raw matter and scalar spin evolution

For a comoving, no-flux raw fluid:

```text
D_t(n_f) + n_f*Theta = 0
D_t(rho) + (rho+p)*Theta = 0
p = w*rho.
```

Since `q` is quadratic in `n_f`:

```text
D_t(q) + 2*q*Theta = 0.
```

The selected effective energy equation then follows algebraically:

```text
D_t(rho-q) + (rho-q+p-q)*Theta
 = [-D_t(rho) + D_t(q)]
   + [rho+p-2q]*Theta
 = 0.
```

For radiation, the radial profile is not assigned a homogeneous
`a^-4` law. Instead, the initial profile is finite and the lapse is obtained
from the local radial effective Euler equation:

```text
D_r(p_eff) + (rho_eff+p_eff)*a_r = 0.
```

This is why a synchronous lapse `N=1` is not silently used for an arbitrary
radial pressure profile.

## 5. What radial gradients do and do not establish

The scalar closure gives a radial gradient `D_r(q)` and therefore a radial
effective pressure gradient. It does **not** establish:

* a unique microscopic spin transport law;
* the vanishing of all derivative spin terms;
* the absence of polarization, spin alignment, or shell correlations;
* the absence of effective heat flux;
* equality of radial and tangential pressures for every Weyssenhoff state;
* a surface spin-current condition.

The prototype reports the C1 result as `PASS_WITH_LIMITATIONS` and records
the full spin-current transport status as `UNRESOLVED`. It rejects profiles
where the effective enthalpy `rho_eff+p_eff` vanishes while a pressure
gradient is present, because the reduced lapse equation would be singular.

## 6. Conservation tests

The engine separately records:

1. raw number conservation residual under the declared scalar evolution;
2. raw energy conservation residual;
3. effective energy conservation residual;
4. radial effective momentum residual;
5. scalar spin correction evolution residual;
6. full tensor spin-current status.

The first five are algebraic closure audits on an initial slice, not a
time-evolution measurement. The sixth remains `UNRESOLVED`; marking it
`PASS` would overstate what the random-spin average proves.

## 7. Explicit non-mixing rule

No code path imports the minimally coupled Dirac pressure sign into this
closure. If a future phase studies the Dirac branch, it must define its own
matter variables, first-law/temperature relation, spin tensor, and
conservation tests. A coefficient switch is not an acceptable implementation.
