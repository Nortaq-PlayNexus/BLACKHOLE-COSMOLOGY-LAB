# Phase 3 report 03 — Dimensional and symbol audit

**Status:** all independent symbolic checks pass.

## 1. Unit layers

The repository has two distinct unit layers:

1. **Source/SI notation:** `G`, `c`, `hbar`, energy density, pressure, and
   number density retain their physical dimensions.
2. **v1 numerical normalization:** `G=c=hbar=1`, `kappa=8*pi`,
   dimensionless scale factor, and geometrized density/pressure values.

The normalized values used for the bounce are experiment parameters. They are
not an SI calibration of an early-universe temperature, fermion abundance, or
black-hole mass.

## 2. Independent SI dimensions

The table uses the ordered basis `(mass, length, time)`.

| Symbol | Dimension |
|---|---|
| `G` | `M^-1 L^3 T^-2` |
| `c` | `L T^-1` |
| `hbar` | `M L^2 T^-1` |
| `kappa=G/c^4` | `M^-1 L^-1 T^2` |
| `n_f` | `L^-3` |
| `hbar*c` | `M L^3 T^-2` |
| `s^2=(hbar*c*n_f)^2/8` | `M^2 T^-4` |
| `rho` or `p` | `M L^-1 T^-2` |
| `alpha=kappa*(hbar*c)^2/32` | `M L^5 T^-2` |
| `q=alpha*n_f^2` | `M L^-1 T^-2` |
| `kappa*rho` | `L^-2` |
| `c^2*kappa*rho` | `T^-2` |
| `H` | `T^-1` |

Therefore `kappa*rho` is a curvature dimension, while `c^2*kappa*rho`
has the time dimension needed for a physical `H^2`. The geometrized
equations set `c=1`, so the distinction is hidden numerically.

## 3. Symbol and normalization rules

The following rules are required to avoid silent convention mixing:

* `s^2` is a spin-density invariant; it is not itself `alpha*n_f^2`.
* `q=kappa*s^2/4` for the random-spin-fluid branch.
* Only after inserting `s^2=(hbar*c*n_f)^2/8` may one write
  `q=alpha_spin*n_f^2`.
* `alpha_spin=kappa*(hbar*c)^2/32`.
* The Dirac branch has a different spin average and
  `alpha_dirac=9*kappa*(hbar*c)^2/16`; its pressure sign is also different.
* `n_f` is a physical number density in the source equations, but `n_f0` in
  the normalized v1 experiment is a derived dimensionless parameter.
* `a` is dimensionless in the v1 flat integration. In a closed metric source,
  the scale-factor/radial-coordinate convention must be stated before
  assigning it a length dimension.

## 4. Constraint dimensions

In the v1 normalized flat model:

```text
H^2 = (kappa/3)*rho_eff
a_ddot/a = -(kappa/6)*(rho_eff + 3*p_eff).
```

Both sides have inverse-time-squared dimensions after geometrization. With
physical units, the corresponding factors of `c^2` depend on whether the
stress source is represented as energy density or mass density. No SI
conversion is inferred from the normalized code.

## 5. Machine-verifiable result

`independent_symbolic_ec_audit.py` checks:

* `kappa*s^2/4 = kappa*(hbar*c)^2*n_f^2/32`;
* the random-spin-fluid continuity identity;
* the nonzero `6*H*q` residual for the copied Dirac pressure sign under the
  v1 component laws;
* the analytic flat-bounce acceleration;
* the coefficient ratio `alpha_dirac/alpha_spin=18`;
* all dimensions in the table.

The generated artifact reports `all_dimension_checks_pass: true`.
