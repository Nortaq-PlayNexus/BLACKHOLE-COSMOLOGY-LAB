# Phase 11 — linearized ensemble and spin transport

## 1. Local setup

In a local inertial frame:

```text
g_ab = eta_ab = diag(1,-1,-1,-1)
u^a  = (1,0,0,0)
S_0i = 0          (Frenkel condition at linear order)
```

Let `delta S_ij` be the spatial spin perturbation and let spatial derivatives be along `x`.

## 2. The derivative spin current

Define

```text
K_mn^l = u_(m S_n)^l = (1/2)(u_m S_n^l + u^l S_nm).
```

At linear order in the unpolarized background:

* for a spatial `l`, `K_mn^l` is nonzero only when exactly one of `m,n` is the time index;
* `K_mn^0` can have two spatial indices, but `l=0` does not occur in the projected derivative term because the projector is spatial.

The derivative stress is

```text
T^(deriv)_mn = -2 P^{rl} D_r K_mnl,
P^{rl} = h^{rl} = g^{rl}-u^r u^l.
```

With `P` and `l` spatial, `K_mnl` has exactly one time index. Therefore

```text
T^(deriv)_00 = 0
T^(deriv)_ij = 0
T^(deriv)_0i != 0 in general.
```

The surviving linear term is a **mixed heat-flux** contribution, not a radial pressure perturbation. For example, with `S_xy!=0` and a radial derivative, `T_0y` is nonzero.

This is a tensor-structure result. Its overall sign depends on the source's index convention; the structural statement does not.

## 3. Ensemble mean

The declared average satisfies

```text
<S_ab> = 0
<D_a S_bc> = D_a<S_bc>.
```

Hence

```text
<T^(deriv)_mn> = -2 P^{rl} D_r <K_mnl> = 0.
```

The mean stress is exactly the perfect fluid of Section 1 of the previous report. The derivative term does not enter the averaged equations.

## 4. Spin transport

The BHL transport equation is

```text
nabla_l(u^l S_mn)
  = 2 u^r u_[m nabla_|l|(u^l S_{r|n]}).
```

Write `S = S_background + delta S` and set the background to zero.

Left side, at linear order:

```text
nabla_l(u^l delta S_mn)
  = u^l partial_l delta S_mn + Theta*delta S_mn
```

but `Theta` is first order and multiplies the zero background, so the principal part is `u^l partial_l delta S_mn`.

Right side: every term contains either `S_background` or `partial u * S_background`. With `S_background=0`, it vanishes. Thus

```text
u^l partial_l delta S_mn = 0
```

at leading order: the spin perturbation is advected, with zero propagation speed relative to the fluid.

## 5. What if the background is polarized?

If `<S_ab> != 0`, then:

* the mean derivative stress is not zero;
* the spin-transport RHS contains `partial u * S_background`, coupling spin to velocity gradients;
* the shear and vorticity stress terms can contribute at first order.

The invariance argument then fails. This is the main scope limit.

## 6. What if the average does not commute?

If

```text
<D S> != D<S>,
```

then the averaged derivative stress is a nonzero source even with `<S>=0`. That source would have to be specified by a microscopic model. It is not set to zero by geometry.

## 7. Summary

| Statement | Status |
|---|---|
| Linear derivative stress is heat-flux-like | derived structurally |
| Its ensemble mean vanishes under the declared assumptions | derived |
| Spin perturbation is advective at zero background spin | derived at leading order |
| Nonzero background polarization preserves this | rejected |
| Noncommuting average preserves this | not established |
| Full tensor spin dynamics is solved | no |
