# Phase 11 — relation to the Phase 9 causal bound

## 1. Phase 9 bound

For the reduced matter block:

```text
x = q/rho
W/rho = (1+w)-2x
c_s^2 = [w*(1+w)-2x]/[(1+w)-2x]
causal bound: x <= w*(1+w)/2
acceleration threshold: x > (1+3w)/4
gap: (1-w)*(1+2w)/4.
```

For radiation the bound is `2/9` and the threshold is `1/2`.

## 2. What Phase 11 changes

Under the declared ideal, zero-mean, isotropic ensemble:

* the derivative spin stress contributes no pressure term at linear order;
* its mean vanishes;
* the spin perturbation is advective;
* the spin sector factorizes from the acoustic determinant.

Therefore the acoustic block, and hence the Phase 9 bound, is unchanged.

Phase 11 does **not**:

* relax the bound;
* strengthen it into a full Einstein–Cartan theorem;
* establish that the ensemble assumptions are valid;
* change the energy-condition analysis.

## 3. What Phase 11 adds

It closes one specific loophole: the possibility that the derivative spin stress introduces a new acoustic root that the Phase 9 matter-block analysis missed. Under the stated assumptions, it does not.

The remaining loopholes are different:

* nonzero background polarization;
* noncommuting averaging;
* anisotropic spin variance;
* nonideal transport;
* boundary spin;
* a different `q(n)` or matter action.

## 4. Consistency checks

At the acceleration threshold:

```text
c_s^2 = -(1+2w)
W/rho = (1-w)/2 > 0   (w<1).
```

At a flat turning point:

```text
x=1,  c_s^2=w+2 > 1,  W/rho=w-1 < 0.
```

These values are properties of the acoustic block and are not changed by the spin factorization.

Energy conditions at the causal bound still hold for `0<=w<1`; the bound is still stricter than NEC and SEC.

## 5. Does this strengthen the no-go?

It strengthens the **scope of the reduced-model no-go**: the derivative spin stress does not rescue it. It does not strengthen it into a no-go for all Weyssenhoff formulations, because the ensemble assumptions are doing the work.

The strongest honest statement is:

> Within the declared ideal zero-mean isotropic Weyssenhoff ensemble, the Phase 9 acoustic bound is the complete matter-block bound; the derivative spin stress adds only advective zero-speed modes. Outside that ensemble, the question remains open.

## 6. Relation to the Phase 10 decision

Phase 10 decided B, confirmed with qualifications, and identified the full Weyssenhoff principal symbol as the strongest new lead. Phase 11 addresses that lead conditionally: it shows why the derivative stress does not change the mean-field symbol, and it identifies the assumptions that would have to fail for the full symbol to differ.

## 7. Summary

| Question | Answer |
|---|---|
| Does Phase 11 weaken the Phase 9 bound? | no |
| Does it extend it to all realizations? | no |
| Does it close the derivative-stress loophole in the mean-field model? | yes, conditionally |
| Are the ensemble assumptions proven? | no |
| Is a full EC principal symbol established? | no |
| Is a regular bounce established? | no |
