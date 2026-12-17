# Phase 7 — independent verification report

## 1. Verification boundary

The audit in
`verification/independent_phase7_audit.py` is independently written for this
phase. It does not import production code or the Phase 3–6 validation
modules. It checks displayed algebraic identities and deliberately does not
integrate a spacetime.

Run:

```powershell
python research/v7/verification/independent_phase7_audit.py `
  --output research/v7/artifacts/independent_phase7_audit.json
```

The reproducible phase runner also executes it:

```powershell
python research/v7/validation/run_phase7_validation.py `
  --output-dir research/v7/artifacts
```

## 2. Checks

### 2.1 Weyssenhoff algebra

In a comoving orthonormal frame the Frenkel condition removes
`S_0i`, leaving a spatial antisymmetric bivector. The script verifies

```text
S_ij=-S_ji,
S_ab u^b=0,
(1/2)S_ab S^ab=S_12^2+S_13^2+S_23^2.
```

### 2.2 Correlation and transport

The script constructs

```text
C_ijkl=(s^2/3)
        (delta_ik delta_jl-delta_il delta_jk)
```

and verifies its spin-scalar contraction. It also checks

```text
D_u(n_f)=-Theta n_f,
D_u(s^2)=-2Theta s^2,
D_u(q)=-2Theta q
```

for `q=alpha*n_f^2`.

### 2.3 Full spherical conservation

Direct Christoffel expansion of the mixed source

```text
T^a_b =
[[rho, -A Q/N, 0, 0],
 [N Q/A, -p_r, 0, 0],
 [0, 0, -p_t, 0],
 [0, 0, 0, -p_t]]
```

returns zero residual for equations (9)–(10) of
`05_EFFECTIVE_STRESS_ENERGY_DECOMPOSITION.md`.

### 2.4 Reduced principal symbol

The script factors the determinant as

```text
lambda[-lambda^2 W+w(1+w)rho-2q]
```

and verifies the `q=0` limit `c^2=w`.

### 2.5 Negative tests

The audit also requires two non-identities:

1. an axisymmetric radial covariance with
   `sigma_parallel^2-sigma_perp^2=2 epsilon` is not isotropic for generic
   `epsilon`;
2. imposing both raw and effective radial Euler equations leaves the
   residual `D_r(q)+2q*a_r`, which is not identically zero.

These tests prevent the validation suite from passing only because the
unresolved tensor terms were silently set to zero.

## 3. Interpretation

An audit pass means that the conditional reduction and its stated
conservation/principal-symbol identities are internally consistent. It does
not prove:

* a microscopic kinetic theory;
* a generic Weyssenhoff ensemble;
* a global boundary/exterior match;
* constraint propagation for a numerical gauge system; or
* a collapse, bounce, horizon, or singularity-avoidance trajectory.

