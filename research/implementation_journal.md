# Implementation journal

## 2026-12-17 — workspace inspection and source verification

* Inspected `C:\Users\PlayNexus`; it contains unrelated user projects.
* Confirmed `C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB` did not exist.
* Confirmed Python 3.12.10 and Git are available.
* Created a new local Git repository on branch
  `development/v1-implementation`; no remote was configured.
* Verified source metadata and equations through arXiv HTML for
  arXiv:1410.3881, arXiv:2007.11556, and arXiv:2008.02136, and through the
  Planck and SciPy stable references.

## Development log

Detailed implementation and test entries are appended as each phase is
completed. The journal must record actual commands and outcomes; it must not
be used to claim tests that were not run.

## 2026-12-17 — engine, validation, exports, and interface

* Installed the pinned Python 3.12 environment with NumPy 2.2.3, SciPy 1.15.2,
  SymPy 1.13.3, Matplotlib 3.10.1, PySide6 6.8.2.1, PyQtGraph 0.13.7,
  pytest 8.3.5, and pytest-cov 6.0.0.
* Implemented standard GR FLRW component scaling and second-order background
  evolution, with matter/radiation/vacuum separation and analytical fixtures.
* Implemented the source-derived effective Einstein–Cartan correction using
  `s²=(hbar*c*n_f)²/8` and `alpha=kappa*(hbar*c)²/32`, without mixing a second
  spin convention.
* Implemented the sourced Kantowski–Sachs equations from the inspected paper
  as an explicitly labelled research prototype. Particle production remains
  disabled and raises a documented `NOT IMPLEMENTED` boundary if requested.
* Implemented a reduced homogeneous collapse model with scale-factor floor and
  reduced areal-radius/horizon diagnostics. It is not labelled as a full
  Tolman solution.
* Implemented finite-value, boundary, continuity, constraint, dimensional,
  bounce, and solver-refinement checks. Exact component-law conservation
  residuals are retained alongside a finite-difference residual diagnostic.
* Implemented deterministic Cartesian parameter sweeps, SQLite metadata
  persistence, source-library seeding, reproducibility manifests, CSV/NPZ
  outputs, Markdown reports, chart exports, and SHA-256 checksums.
* Implemented the PySide6 workstation, worker-thread execution, selectable
  PyQtGraph plots, source search, experiment history, validation view, and
  explicit illustrative (not photographic) spacetime diagram.

## Verification outcomes

* `scripts/test.ps1`: **24 passed**, 14 dependency deprecation warnings from
  Matplotlib/PyParsing; no test failures.
* Offscreen PySide6 smoke launch: **passed**, 12 navigation pages constructed;
  the seeded library contained 6 records and the local history was readable.
* `scripts/validate.ps1` completed all four headless workflows:
  * EXP-01 GR reduced collapse: solver succeeded; status
    `OUTSIDE MODEL DOMAIN` after the configured scale-factor floor, with a
    separate horizon diagnostic event. This is not classified as proof of a
    physical singularity.
  * EXP-02 effective Einstein–Cartan bounce: solver succeeded; status `PASS`
    for the specified numerical checks, with a source-conditional bounce
    candidate.
  * EXP-03 Kantowski–Sachs prototype: solver succeeded; status
    `OUTSIDE MODEL DOMAIN` after the configured `Y` floor.
  * EXP-04 observational background comparison: solver succeeded; status
    `PASS` for numerical checks; H0 calibration, sigma8, and CMB spectra remain
    explicit `NOT IMPLEMENTED` comparison rows.
* An exported EC manifest was rerun with `--manifest --no-convergence` and
  reproduced the same event time and `PASS` status.
