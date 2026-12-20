# Bounce model assumption audit

## Declared reduced assumptions

- `p=w*rho` with constant `w` at the comparison point.
- `q=alpha*n_f^2`.
- `D_t n_f+n_f*Theta=0`, hence `n_f proportional to a^-3`.
- raw conservation `D_t rho+(rho+p)*Theta=0`.
- effective source `rho_eff=rho-q`, `p_eff=p-q`.
- reduced isotropic matter block.

Under these assumptions:

```text
x=q/rho
causal:       x <= w(1+w)/2
acceleration: x >  (1+3w)/4
gap:          (1-w)(1+2w)/4 > 0 for 0<=w<1.
```

The gap identity is a DERIVATION from the declared closure, not a general EC theorem.

## Curvature at a turn

```text
flat k=0:   x=1
closed k=+1: 0<x<1
open k=-1:  x>1
```

The pointwise sets are disjoint, so no curvature case admits both conditions. This is a CONDITIONAL result for the reduced model.

## Equality boundaries

```text
x=w(1+w)/2: c_s^2=0
x=(1+3w)/4: c_s^2=-(1+2w), W=(1-w)/2>0 for w<1.
```

At `w=1` both are `x=1` and `W=0`: degenerate.

## Rescaling

Define `x=q/rho`. A change `q -> R*q` means `x -> R*x`. Then

```text
causal:       x <= w(1+w)/(2R)
acceleration: x >  (1+3w)/(4R)
gap:          (1-w)(1+2w)/(4R).
```

For `R>0` the sign and ordering are invariant; the numerical bounds and `a_b proportional to sqrt(R)` are not. This is a change of the coefficient in the same variable, not a proof that a different physical spin tensor is equivalent.

**Gate: CONDITIONAL.**
