# Independent reduced bounce derivation

## 1. Governing equations

Reduced isotropic model:

```text
rho_eff = rho-q
p_eff   = p-q
H^2+k/a^2 = (kappa/3)*rho_eff
a_ddot/a  = -(kappa/6)*(rho_eff+3*p_eff)
```

Declared closure used for the comparison:

```text
p = w*rho
q = alpha*n_f^2
D_t n_f + n_f*Theta = 0
D_t rho + (rho+p)*Theta = 0
```

This implies `rho proportional to a^(-3(1+w))`, `q proportional to a^(-6)`, and `x=q/rho proportional to a^(-3(1-w))`.

## 2. Friedmann turning point

At `H=0`:

```text
k/a^2 = (kappa/3)*rho_eff.
```

```text
k=+1: rho_eff=3/(kappa*a^2)>0  => x=1-y, y=3/(kappa*rho*a^2)>0
k=0:  rho_eff=0              => x=1
k=-1: rho_eff=-3/(kappa*a^2)<0 => x=1+y>1
```

## 3. Acceleration condition

```text
a_ddot/a = -(kappa/6)*[(1+3w)*rho-4*q].
```

A genuine local minimum requires `a_ddot>0`, hence

```text
x > (1+3w)/4.
```

This is necessary, not sufficient; `H=0` and regularity are also required.

## 4. Reduced matter hyperbolicity

```text
W = rho_eff+p_eff = (1+w)*rho-2*q
c_s^2 = [w*(1+w)*rho-2*q]/W.
```

For `0<=w<=1`, `W>0` and `0<=c_s^2<=1` are equivalent to

```text
x <= w*(1+w)/2.
```

The upper equality is `c_s^2=0`; beyond it the acoustic speed is imaginary. `c_s^2<=1` fails for `w>1` when `W>0`.

## 5. Intersection

Pointwise, the causal set and accelerating set are

```text
C = {x: x <= w(1+w)/2}
A = {x: x > (1+3w)/4}.
```

Their separation is

```text
inf A - sup C = (1+3w)/4 - w(1+w)/2
              = (1-w)(1+2w)/4.
```

For `0<=w<1` this is positive, so `C intersect A` is empty. This is independent of curvature; curvature only selects which `x` values can occur at a turn.

## 6. Equation-of-state and boundary cases

| `w` | Causal `x` | Accelerating `x` | Intersection |
|---:|---|---|---|
| `0` | `x<=0` | `x>1/4` | none except `x=0` fails acceleration |
| `1/3` | `x<=2/9` | `x>1/2` | none |
| `1` | `x<=1` (strict for `W>0`) | `x>1` | none; `x=1` has `W=0` |
| `0>w>-1` | bound negative or energy conditions fail | varies | no physically admissible nontrivial point |
| `w>1` | `c_s^2<=1` fails | — | no causal domain |

At `q=0`, `x=0`: the block is causal for `0<=w<=1` (`c_s^2=w`), but acceleration requires `0>(1+3w)/4`, which fails.

At the equality boundaries:

```text
x = w(1+w)/2: c_s^2=0
x = (1+3w)/4: c_s^2=-(1+2w), W=(1-w)/2>0 (w<1).
```

## 7. Curvature cases

| Curvature | Turn `x` | Causal possible? | Accelerating? |
|---|---|---|---|
| flat `k=0` | `1` | no for `w<1` (`c_s^2=w+2>1`, `W<0`) | yes for `w<1` |
| closed `k=+1` | `0<x<1` | possible only for `x<=w(1+w)/2` | then fails because threshold is larger |
| open `k=-1` | `x>1` | no for `0<=w<=1` | yes for `w<1` |

## 8. Spin-normalization dependence

For `q -> R*q`, `R>0`, `x -> R*x`, both thresholds divide by `R`:

```text
C_R = {x: x <= w(1+w)/(2R)}
A_R = {x: x > (1+3w)/(4R)}
gap_R = (1-w)(1+2w)/(4R)>0.
```

The qualitative incompatibility is normalization-independent for `R>0`. The numerical bounds and bounce scale are not.

## 9. Scope

This is a reduced isotropic effective-fluid result. It is not a universal no-go theorem for Einstein–Cartan cosmology. It assumes the declared source, barotropic `p=w*rho`, `q proportional to n_f^2`, and number conservation. It does not include the full spin-current tensor, anisotropy, heat flux, or boundary data.
