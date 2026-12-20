# Phase 12 — independent reproduction of Phase 11

## 1. What was rerun

The Phase 11 standalone audit was executed without modification:

```text
python research/v11/verification/independent_phase11_audit.py \
  --output <temporary path>
```

Result:

```text
status:      PASS
checks:      11
failed:      []
```

This reproduces the Phase 11 handoff claim that its independent audit passes.

## 2. What was checked independently in Phase 12

Phase 12 did not merely rerun the Phase 11 test. It reconstructed the underlying statements:

| Phase 11 statement | Phase 12 check |
|---|---|
| Mean derivative spin stress vanishes | Linear term in `S`; average commutes; `<S>=0` |
| Linear derivative stress is heat flux | Tensor `K_mn^l=u_(m S_n)^l` has one time index for spatial `l`; only mixed components survive |
| Spin transport is advective | Transport RHS is linear in background spin; zero background removes velocity coupling |
| Spin block factorizes | Block determinant with `M_t=I`, `M_x=0` gives `(-lambda)^m` times the acoustic determinant |
| Acoustic determinant unchanged | Direct comparison with the Phase 9 polynomial |
| Nonzero polarization/time coupling changes it | Negative-control matrices |

## 3. Independent Phase 12 result

The Phase 12 audit reproduces the structural conclusion and adds two findings:

1. The covariance modes (isotropic variance and traceless anisotropy) also factorize as zero-speed modes under ideal transport.
2. The zero-speed sector can fail strong hyperbolicity through a Jordan block even when all eigenvalues are real.

The second point is a qualification of Phase 11, not a contradiction of its nonzero acoustic-speed result.

## 4. Ambiguities retained

* The exact tensor map from the spin covariance to the effective stress depends on the spin action and normalization. Phase 12 does not claim a unique coefficient.
* The projected spin-transport equation is used as recorded in the Phase 6/7 register; a full derivation from a chosen action remains open.
* Nonzero background polarization, noncommuting averaging and nonideal transport are not solved.

## 5. Verdict

Phase 11 is **CONFIRMED WITH QUALIFICATIONS**:

* its nonzero acoustic determinant result is reproduced under the declared assumptions;
* its claim that the spin sector factorizes is structurally correct;
* its conclusion does not extend to strong hyperbolicity, which Phase 12 finds not established.
