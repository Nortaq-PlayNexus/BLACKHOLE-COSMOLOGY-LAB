# Phase 6 — spin transport and closure audit

## 1. The selected branch

Phase 6 retains only the random-spin/Weyssenhoff convention:

```text
s^2       = (hbar*c*n_f)^2/8
q         = kappa*s^2/4
rho_eff  = rho-q
p_eff    = p-q.
```

This is the branch independently reconciled in Phase 3. The Dirac-spinor
branch is not a fallback closure.

## 2. What the scalar reduction assumes

The Phase 5 C1 closure assumes, at every accepted point:

1. a raw perfect fluid with `p=w*rho`;
2. a Frenkel-type spin tensor;
3. zero mean spin orientation;
4. isotropic second spin moment;
5. no unresolved spin-gradient correlation;
6. comoving conserved number density;
7. `p_r_eff=p_t_eff=p_eff`;
8. zero heat flux.

Under these assumptions:

```text
D_t(n_f) + n_f*Theta = 0
D_t(rho) + (rho+p)*Theta = 0
D_t(q) + 2*q*Theta = 0
D_t(rho-q) + (rho+p-2*q)*Theta = 0.
```

The last identity is independently verified in
`artifacts/independent_covariant_audit.json`.

It is a scalar identity of the declared closure, not a derivation of the
full spin-fluid dynamics.

## 3. The missing tensor information

The inspected Weyssenhoff dynamics contains:

```text
T^s_mn =
  (rho_s+p_s)u_m u_n - p_s g_mn
  - 2*(g^rl+u^r*u^l) nabla_r[u_(m S_n)l]
```

and a spin transport equation

```text
nabla_lambda(u^lambda S_mn)
  = 2*u^rho*u_[m*nabla_|lambda|(
        u^lambda S_{rho|nu]}).
```

These are Brechet, Hobson & Lasenby,
arXiv:0706.2367v1, Eqs. (24) and (29). Their role here is structural:
they expose degrees of freedom that the scalar `q(n_f)` relation does not
specify. Their normalization is not used to alter the audited project
coefficient.

In an inhomogeneous radial state, the derivative term can generate:

* a radial energy flux;
* unequal radial and tangential stresses;
* couplings to acceleration and shear;
* dependence on orientation gradients and correlations.

Spherical symmetry alone does not set these terms to zero.

## 4. Why averaging is not automatically transport

The pointwise conditions

```text
<S_mn> = 0
<S_mn S_ab> = isotropic second moment
```

are ensemble statements. To use them during evolution one must establish,
from a specified action, kinetic model, collision/relaxation model, or
equivalent covariant prescription, that:

```text
<nabla S> = 0,
```

the isotropic second moment remains isotropic, and no boundary flux changes
the ensemble. None of these implications follows from spherical symmetry or
from the algebraic Cartan equation.

The scalar relation `q proportional to n_f^2` fixes one second moment. It does
not specify all tensor correlations needed by the derivative stress or prove
that the spin transport equation preserves C1.

## 5. Closure inventory

| Quantity/equation | Phase 6 status |
|---|---|
| `n_f` scalar conservation | **CONDITIONAL** under comoving no-flux assumption |
| raw equation of state `p=w*rho` | **CONDITIONAL** model assumption |
| `q=kappa*(hbar*c)^2*n_f^2/32` | **VERIFIED** for selected reduction |
| effective scalar energy identity | **VERIFIED** conditionally |
| radial effective pressure | **UNRESOLVED** for full spin stress |
| tangential effective pressure | **UNRESOLVED** for full spin stress |
| effective radial heat flux | **UNRESOLVED** |
| spin orientation transport | **UNRESOLVED** |
| spin-gradient correlations | **UNRESOLVED** |
| surface spin flux | **UNRESOLVED** |

## 6. The tempting but invalid shortcut

The following would define a phenomenological GR-like perfect-fluid model:

```text
T^mu_nu = diag(rho-q, -(p-q), -(p-q), -(p-q))
q = alpha*n_f^2
number conservation + raw EOS.
```

It would be mathematically possible to write equations for that *surrogate*
after separately proving hyperbolicity and boundary compatibility. It would
not, however, be honest to label its trajectories a full inhomogeneous
Weyssenhoff evolution without proving that the discarded spin tensor
equations reduce to it.

Phase 6 therefore does not implement that shortcut.

## 7. No-go conclusion

The selected scalar closure is sufficient for the Phase 5 initial-slice
diagnostics and for the homogeneous Phase 4 identity. It is not sufficient
evidence for a covariant radially inhomogeneous dynamical Weyssenhoff fluid.

**Classification:** **UNRESOLVED** matter closure; **NO-GO** for the Phase 6
dynamical solver.
