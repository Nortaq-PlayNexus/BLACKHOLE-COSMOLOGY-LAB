# Averaging-operator derivation

## 1. Explicit weighted average

For a domain `[a(x), b(x)]`, a weight `W(x,y)` and a field `S(x,y)`:

```text
<S>(x) = [ integral_a^b W(x,y) S(x,y) dy ]
         / [ integral_a^b W(x,y) dy ].
```

Write `mu = integral_a^b W dy`.

## 2. Spatial commutator

```text
<S_x> - d_x<S>
  = (1/mu) * {
      <S> * [ integral W_x dy + b' W_b - a' W_a ]
      - integral W_x S dy
      - b' W_b S_b
      + a' W_a S_a
    }.
```

For a fixed domain (`a'=b'=0`) and `x`-independent weight (`W_x=0`), the commutator is zero.

For a fixed domain but `x`-dependent weight:

```text
C_x = (1/mu) * [ <S> integral W_x dy - integral W_x S dy ].
```

For a moving domain with uniform weight (`W=1`, `mu=L=b-a`):

```text
C_x = (L'/L)<S> - (b' S_b - a' S_a)/L.
```

## 3. Temporal commutator

```text
<S_t> - d_t<S>
  = (1/mu) * {
      <S> * [ integral W_t dy + b_t W_b - a_t W_a ]
      - integral W_t S dy
      - b_t W_b S_b
      + a_t W_a S_a
    }.
```

For a fixed domain and time-independent weight, it vanishes.

## 4. Nonlinear comparison

Let `F(S)=S^2`. Define the mean `m=<S>` and the perturbation `delta S` with mean `d=<delta S>`.

At first order in `delta S`:

```text
delta <F> = 2 <S delta S> = 2 (m d + Cov(S,delta S))
F(m+d) first order = 2 m d.
```

The difference is

```text
2 Cov(S,delta S).
```

Therefore zero mean of the perturbation (`d=0`) is **not** sufficient for the two orders to agree. The covariance must also vanish.

At second order, the difference includes the variance of `S`, the variance of `delta S`, and their correlation.

## 5. Application to spin averaging

The Phase 14C statement that first-order averaging commutes when `<delta S>=0` is too weak. For a quadratic effective source, the correct first-order condition is

```text
<S delta S> = <S><delta S>   (zero covariance),
```

or a proof that the perturbation is uncorrelated with the background. An isotropic ensemble with `<S>=0` and `<delta S>=0` but `<S delta S>!=0` would not commute.

## 6. Curved spacetime and measures

In curved spacetime the average must specify its volume measure and the transport of the domain. Derivatives of the measure and boundary terms produce the same structure as `W_x` and `a'`, `b'` above. No covariant averaging theorem is established in this phase.
