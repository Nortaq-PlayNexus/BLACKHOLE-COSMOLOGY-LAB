# Phase 9 — causal-bound derivation

## 1. Question

Where does the Phase 8 restriction `q<=2*rho/9` for radiation come from, and
what exactly does it establish?

The answer is not "the dominant energy condition" and not "the speed of light
in the full Einstein–Cartan theory".  It is a condition on the principal
symbol of the explicitly reduced matter block.

## 2. Conventions and variables

```text
signature:  (+---)
kappa:      8*pi*G/c^4
p:          w*rho
q:          kappa*(hbar*c)^2*n_f^2/32
rho_eff:    rho-q
p_eff:      p-q
W:          rho_eff+p_eff = (1+w)*rho-2*q
x:          q/rho
```

Units are geometrized (`G=c=hbar=1`) where numerical values are needed.  The
ratio `x` is dimensionless and independent of the length unit.

## 3. Matter assumptions

The bound uses only the reduced Model B assumptions:

1. a common macroscopic four-velocity;
2. a Frenkel-type spatial spin tensor;
3. zero first spin moment;
4. isotropic second spin moment;
5. ideal density-level spin transport;
6. commuting ensemble average and differentiation;
7. fixed transported `s^2/n_f^2=(hbar*c)^2/8`;
8. conserved particle number;
9. no spin torque, diffusion, collision polarization or boundary injection;
10. a declared raw equation of state `p=w*rho`;
11. `Q=0` and `p_r=p_t=p-q` as ensemble-mean consequences;
12. effective rather than simultaneous raw radial conservation.

These are model assumptions.  They do not follow from spherical symmetry.

## 4. Linearized principal system

In a local inertial frame, let

```text
X = (delta n_f, delta rho, delta v)
```

where `delta v` is the radial velocity perturbation.  With
`q=alpha*n_f^2` and `alpha=kappa*(hbar*c)^2/32`:

```text
number:     d_t(delta n) + n*d_x(delta v) = 0

effective
energy:     d_t(delta rho-delta q) + W*d_x(delta v) = 0

radial
momentum:   W*d_t(delta v) + w*d_x(delta rho) - d_x(delta q) = 0
```

Using `delta q=2*alpha*n*delta n` gives

```text
M_t = [[1,          0, 0],
       [-2*alpha*n, 1, 0],
       [0,          0, W]]

M_x = [[0,          0, n],
       [0,          0, W],
       [-2*alpha*n, w, 0]].
```

## 5. Characteristic determinant

```text
det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The `lambda=0` root is the advected mode.  The two acoustic roots obey

```text
W*lambda^2 = w*(1+w)*rho-2*q,
c_s^2 := lambda^2
       = [w*(1+w)*rho-2*q] / [(1+w)*rho-2*q].
```

This is the speed of the scalar matter mode in the local fluid frame.

## 6. Domain of validity

For `rho>0`, `q>=0`, `0<=w<=1` and `W>0`:

```text
c_s^2 >= 0
  <=> w*(1+w)*rho-2*q >= 0
  <=> q <= w*(1+w)*rho/2

c_s^2 <= 1
  <=> (w-1)*(1+w)*rho <= 0
  <=> w <= 1.
```

Thus for `0<=w<1` the domain is exactly

```text
W>0  and  0 <= q <= w*(1+w)*rho/2.
```

The upper bound is a closed boundary with `c_s^2=0`.  The strict hyperbolic
interior has `q<w*(1+w)*rho/2`.  Under the bound,

```text
W >= (1+w)*(1-w)*rho > 0,
```

so `W>0` is automatic for `w<1`.

For radiation:

```text
c_s^2 = [4-18*x] / [12-18*x]
      = [2-9*x] / [6-9*x]
x <= 2/9.
```

At `x=2/9`, `c_s^2=0`.  At the positive-acceleration threshold `x=1/2`,
`c_s^2=-5/3`.  At the flat turning point `x=1`, `c_s^2=7/3`.

## 7. Necessary or sufficient?

Within the matter block, the condition is both necessary and sufficient for
real, subluminal acoustic speeds:

* necessary: a root with `c_s^2<0` is not hyperbolic; a root with `c_s^2>1`
  is spacelike;
* sufficient: if `W>0` and `0<=c_s^2<=1`, both acoustic characteristics lie
  inside the local null cone.

It is not sufficient for the full Einstein–Cartan system.  A complete proof
would need the coupled metric-matter principal symbol, gauge fixation,
constraint propagation, boundary conditions and a junction prescription.
None is supplied by the reduced block.

## 8. What kind of condition is it?

The bound is a characteristic-speed condition.  It is not:

* the weak energy condition (`rho_eff>=0`);
* the null energy condition (`W>=0`);
* the strong energy condition (`rho_eff+3*p_eff>=0`);
* the dominant energy condition.

For `0<=w<1`, all four standard energy conditions still hold at the causal
bound:

```text
rho_eff        = rho*(1-x) > 0
rho_eff+p_eff  = rho*(1+w)*(1-w) > 0
rho_eff+3p_eff = rho*(1-w)*(1+2*w) > 0
```

at `x=w*(1+w)/2`.  The causal bound is stricter than the null and strong
conditions.  This is why calling it an "energy condition" would be wrong.

The distinct failure modes are:

| Locus | Meaning |
|---|---|
| `c_s^2=0` | acoustic speed vanishes; marginal |
| `c_s^2<0` | imaginary acoustic speed; elliptic/gradient instability |
| `W=0` | time matrix singular; acoustic speed undefined |
| `W<0` | wrong-sign kinetic term (ghost-like) and `c_s^2>1` for `w<1` |
| `c_s^2>1` | spacelike characteristic; acausal |

## 9. Dependence on spin averaging

For a general `q(n)` the determinant is

```text
det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-n*q'(n)].
```

Hence

```text
c_s^2 = [w*(1+w)*rho-n*q'(n)] / [(1+w)*rho-2*q].
```

For `q=alpha*n^s`, `n*q'=s*q`:

```text
c_s^2 = [w*(1+w)*rho-s*q] / [(1+w)*rho-2*q].
```

The selected `s=2` gives the Phase 8 formula.  But effective continuity from
raw conservation plus number conservation requires

```text
d_t(rho-q)+(rho+p-2*q)*Theta
  = (q'(n)*n-2*q)*Theta,
```

so `s=2` is also required for the reduced conservation law to close.  A
different averaging law changes both the characteristic bound and the
conservation equation; it cannot be inserted into the Phase 8 inequality while
keeping the rest of the closure fixed.

## 10. Contraction evolution

Under the no-production closure for `p=w*rho`,

```text
rho proportional to a^(-3*(1+w))
q   proportional to a^(-6)
x   proportional to a^(-3*(1-w)).
```

For `0<=w<1`:

```text
d(ln x)/d(ln a) = -3*(1-w) < 0.
```

As `a` decreases during contraction, `x` increases.  A trajectory that starts
in the causal domain must therefore leave it before it can reach
`x>(1+3w)/4`.  This is a dynamical argument within the homogeneous reduced
closure, not merely a comparison at one instant.

For radiation, `x(a)=x0*(a0/a)^2`.

## 11. Limitations

The bound:

* is a matter-block result only;
* assumes the selected ensemble reduction and `q proportional to n_f^2`;
* assumes `p=w*rho` at the comparison point;
* does not include derivative spin stress, heat flux or anisotropy;
* does not prove full Einstein–Cartan causality or well-posedness;
* does not establish a collapse or a bounce.

## 12. Result

> For the selected reduced Weyssenhoff model with `0<=w<1`, the matter-block
> causal domain is `0<=q<=w*(1+w)*rho/2` with `W>0`.  It is a
> principal-symbol hyperbolicity/subluminality condition, not an energy
> condition.  For radiation it is `q<=2*rho/9`.
