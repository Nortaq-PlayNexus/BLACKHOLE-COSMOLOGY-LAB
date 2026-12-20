# Phase 11 — source conventions and the Weyssenhoff stress

## 1. Conventions

```text
signature:  (+---)
kappa:      8*pi*G/c^4
units:      G=c=hbar=1 where numerical
u^a u_a:    1
h_ab:       g_ab-u_a u_b
S_ab:       -S_ba,   S_ab u^b=0   (Frenkel)
s^2:        (1/2) S_ab S^ab
```

The project's random-spin coefficient remains

```text
s^2     = (hbar*c*n_f)^2/8
q       = kappa*s^2/4
        = kappa*(hbar*c)^2*n_f^2/32
rho_eff = rho-q
p_eff   = p-q.
```

## 2. Weyssenhoff stress structure

The Phase 6/7 register records the Brechet–Hobson–Lasenby 1+3 decomposition of the Weyssenhoff stress (BHL, arXiv:0706.2367v1, Eqs. (24) and the following decomposition):

```text
T^S_ab =
    (rho_s+4*omega^c S_c) u_a u_b
  - p_s h_ab
  - 2 u_(a D^c S_b)c
  + 4 u_(a a^c S_b)c
  - 2 sigma_(a^c S_b)c
  + 2 omega_(a^c S_b)c.
```

The symbols denote the fluid acceleration `a^c`, shear `sigma_ab`, vorticity `omega_ab`, and the spatial derivative `D`.

The project does not transplant BHL's spin normalization. It uses the selected scalar source of Section 1. The structural decomposition is used only to identify which terms can contribute at a given order.

## 3. Which terms matter at linear order?

Consider a homogeneous background with

```text
<S_ab> = 0
```

and a first-order perturbation `delta S_ab`.

The terms:

```text
4 u_(a a^c S_b)c,  -2 sigma_(a^c S_b)c,  +2 omega_(a^c S_b)c
```

all contain a derivative of `u` (acceleration, shear or vorticity) multiplied by the spin. Since the background spin is zero, their first-order variation is `delta(derivative u) * S_background`, which vanishes. They are second order in perturbations.

The remaining derivative term is

```text
-2 u_(a D^c S_b)c.
```

This is first order in `delta S`. It is the only derivative spin term that survives at linear order in an unpolarized background.

## 4. Ensemble average

The Phase 7 assumptions include

```text
<S_ab> = 0
<D_a S_bc> = D_a<S_bc>.
```

Therefore

```text
< -2 u_(a D^c S_b)c > = -2 u_(a D^c <S_b)c> = 0.
```

The linear derivative term is absent from the mean stress. The quadratic Cartan term is not absent; it gives the scalar `q=alpha*n_f^2`, and its perturbation `delta q=q'(n) delta n` is already part of the reduced acoustic source.

This is why the mean effective stress is the perfect fluid

```text
<T^a_b> = diag(rho-q, -(p-q), -(p-q), -(p-q)).
```

## 5. What is source-supported and what is derived

**Source-supported:** the structure of the BHL stress decomposition and the separate spin-transport equation.

**Derived in Phase 11:** the linear-order term inventory, the heat-flux structure of the surviving derivative term, and the principal-symbol factorization.

**Assumed:** the zero mean, isotropy, commuting average, and ideal transport.

**Not established:** that these assumptions hold for a generic Weyssenhoff solution. That remains the central open problem.

## 6. Consequence

Within the declared ensemble, the derivative spin stress cannot be used to move the acoustic bound. Outside it, especially with nonzero polarization, the decomposition contains additional first-order terms and the conclusion may change.
