# Unaveraged Weyssenhoff matter equations

## Source equations inspected

BHL arXiv:0706.2367v2:

```text
T^s_mn = (rho_s+p_s)u_m u_n - p_s g_mn
         - 2(g^{rho lambda}+u^rho u^lambda)
           nabla_rho[u_(m S_n)lambda]        (Eq. 24)

nabla_lambda(u^lambda S_mu_nu)
  = 2 u^rho u_[mu nabla_|lambda|(u^lambda S_rho|nu])  (Eq. 29)

rho_s = rho-kappa*S^2
p_s   = p-kappa*S^2
p     = w*rho.
```

BHL attribute the effective-GR reduction with Frenkel to Obukhov–Korotky.

## Variables

```text
u^a: 4 components with u^2=1 -> 3 independent
rho: 1
p:   1 (or w + rho)
S_ab: 6 independent antisymmetric components
Frenkel: S_ab u^b=0 -> 3 independent spatial spin components
n_f: 1 if number conservation is included
```

## Equations

```text
stress conservation:      4
spin field equation:      6 (with constraints)
normalization u^2=1:      1
equation of state:        1
number conservation:      1 (if n_f is used)
```

This is enough to describe an ideal Weyssenhoff fluid at the classical level only if the spin field equation and the stress conservation are consistent and the equation of state/thermodynamics is specified.

## Is the unaveraged system closed?

**CONDITIONAL / UNRESOLVED for the project.**

* BHL present a closed effective-GR formulation for the ideal Weyssenhoff fluid.
* The project has not implemented that full tensor system.
* The project’s scalar reduction imposes `Q=0`, `p_r=p_t`, and an isotropic second moment; those are extra assumptions.
* The Frenkel condition is imposed as a model condition in the project, while BHL state it can arise from a rigorous action variation in the OK formulation.
* Boundary spin flux and junction data are not specified.

## Gate

**GATE 4: UNRESOLVED.** No complete, independently reconstructed variational matter model was established from the accessible full texts. The BHL equations provide a source-grounded partial formulation, but not the project’s full closure.
