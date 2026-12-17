# Phase 10 — Phase 9 causal-bound reconstruction

## 1. Claim under audit

Phase 9 reported that for the reduced Weyssenhoff matter block, the requirement of real and subluminal acoustic speeds gives

```text
q <= w*(1+w)*rho/2,
```

and for radiation

```text
q <= 2*rho/9.
```

Phase 10 attempts to falsify this.

## 2. Independent derivation

Use the local inertial frame and variables

```text
X = (delta n_f, delta rho, delta v)
p = w*rho
q = alpha*n_f^2
W = (1+w)*rho-2*q.
```

The declared reduced equations give

```text
d_t(delta n) + n*d_x(delta v) = 0
d_t(delta rho-delta q) + W*d_x(delta v) = 0
W*d_t(delta v) + w*d_x(delta rho) - d_x(delta q) = 0.
```

With `delta q=2*alpha*n*delta n`:

```text
M_t = [[1,          0, 0],
       [-2*alpha*n, 1, 0],
       [0,          0, W]]

M_x = [[0,          0, n],
       [0,          0, W],
       [-2*alpha*n, w, 0]].
```

The determinant is

```text
det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

Therefore

```text
c_s^2 = [w*(1+w)*rho-2*q] / [(1+w)*rho-2*q].
```

This is independently reproduced by the Phase 10 SymPy audit, which does not import Phase 9.

## 3. Domain equivalence

Assume `rho>0`, `q>=0`, `0<=w<=1`, `W>0`.

```text
c_s^2 >= 0
  <=> w*(1+w)*rho-2*q >= 0
  <=> q <= w*(1+w)*rho/2.

c_s^2 <= 1
  <=> (w-1)*(1+w)*rho <= 0
  <=> w <= 1.
```

Thus

```text
0 <= c_s^2 <= 1  <=>  q <= w*(1+w)*rho/2   (for 0<=w<=1, W>0).
```

Under the bound,

```text
W >= (1+w)*(1-w)*rho > 0   (w<1),
```

so `W>0` is automatic for `w<1`.

## 4. Is it necessary, sufficient, or both?

For the reduced matter block, it is both:

* necessary for real and subluminal acoustic roots;
* sufficient for those roots when `W>0`.

It is **not** sufficient for the full Einstein–Cartan system. It does not establish:

* the full coupled principal symbol;
* gauge well-posedness;
* constraint propagation;
* boundary conditions;
* junction conditions;
* a global causal structure.

It is a necessary condition for the matter sector of any such full system that retains this reduced matter block.

## 5. What if W<=0?

For `0<=w<1`:

* `W=0`: the time matrix is singular; the acoustic speed is undefined.
* `W<0`: `c_s^2-1=(w-1)(1+w)rho/W>0`, so `c_s^2>1`. The characteristics are spacelike, and the kinetic term has the wrong sign.

Thus for `0<=w<1`, a causal non-degenerate matter block must have `W>0`, and the bound applies.

For exotic `w` outside `[0,1]`, the classification changes. In particular, `w=-1` can have `c_s^2=1` with `W<0`; it is still a ghost-like source and violates the NEC for `q>0`. It is not a defensible radiation model.

## 6. Attempts to falsify

| Attempt | Result |
|---|---|
| Replace `rho` by `rho_eff` in the sound speed | Wrong. At a flat turn `rho_eff=0` but `c_s^2=w+2`, not zero. |
| Use the Dirac pressure sign with the Weyssenhoff coefficient | Violates continuity by `6*H*q_D`; a different model. |
| Use a different spin averaging `q=alpha*n^s` | Changes both the symbol and the conservation law; the Phase 9 bound cannot be transplanted. |
| Assume `w>1` | `c_s^2<=1` fails for `W>0`. |
| Assume `-1<w<0` with `q>=0` | The causal bound is negative; no nontrivial point, and energy conditions are problematic. |
| Check a different frame | `rho`, `q`, `W` and `x` are common-frame scalars; a common rescaling does not change the ratio. |
| Check a different time slice | The bound is local; the acceleration threshold uses a homogeneous slice. The comparison uses the same `rho` and `q`. |

None falsifies the bound within its stated scope.

## 7. Does it represent the actual characteristic speed of the underlying EC matter?

Only for the explicitly reduced matter block. The full Weyssenhoff source contains derivative spin stress, anisotropy and heat flux. Its principal symbol has not been constructed. The Phase 9 result must therefore be described as:

> A reduced-matter characteristic-speed bound, not the complete Einstein–Cartan characteristic speed.

This is a scope qualification, not an algebra correction.

## 8. Additional assumptions

The derivation uses:

* a local inertial frame;
* a common macroscopic flow;
* `p=w*rho`;
* `q=alpha*n_f^2`;
* number conservation;
* effective continuity and radial momentum;
* isotropic effective stress in the reduced block.

It does not assume entropy conservation beyond the declared raw EOS, nor a specific spin-transport orientation beyond `q proportional to n^2`.

## 9. What the bound establishes

```text
real acoustic speeds?        yes, if x<=bound
subluminal acoustic speeds?  yes, if x<=bound and w<=1
gradient stability?           c_s^2>=0 is the no-imaginary-speed condition
full stability?               not established
full EC causality?            not established
```

The bound is best called a **hyperbolicity and subluminality condition**, with a stability implication for the acoustic mode. It is not an energy condition.

## 10. Findings

**CONFIRMED WITH QUALIFICATIONS**

* The bound is correctly derived from the declared reduced equations.
* It is exact for that block.
* It is not a full EC causality theorem.
* It depends on the spin averaging and the barotropic closure.

**UNRESOLVED**

* The full Weyssenhoff principal symbol and characteristic speeds.

## 11. Verdict

The Phase 9 causal bound survives independent reconstruction. Its scope must remain the reduced isotropic matter block; it cannot be cited as a complete proof of Einstein–Cartan causality.
