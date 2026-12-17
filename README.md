# BLACKHOLE COSMOLOGY LAB

Version 1.0.0 — Windows 11 x64 — Python 3.12 — PySide6

BLACKHOLE COSMOLOGY LAB is a local scientific research workstation for
investigating mathematical models of gravitational collapse, Einstein–Cartan
spin-fluid corrections, anisotropy, and observational compatibility. It is
deliberately an investigation tool, not a claim that the universe formed
inside a black hole.

## Scientific scope

The numerical engine currently contains:

* a standard GR FLRW baseline with matter, radiation, vacuum energy, curvature,
  continuity monitoring, and Friedmann-constraint monitoring;
* a sourced, homogeneous effective Einstein–Cartan spin-fluid model using the
  source-derived correction
  `rho_eff = rho - alpha*n_f**2` and
  `p_eff = p - alpha*n_f**2`;
* a sourced Kantowski–Sachs research prototype with independent `X` and `Y`
  scale factors, directional Hubble rates, mean expansion, and shear;
* a verified reduced homogeneous collapse prototype. It is not a full
  Tolman-metric or numerical-relativity implementation;
* four experiment workflows, parameter sweeps, convergence testing, reports,
  manifests, CSV/NPZ exports, SHA-256 checksums, and SQLite experiment history.

The anisotropic particle-production switch is present but disabled because the
application does not yet implement a quantum-field-theoretic production
prescription. CMB spectra and perturbation evolution are explicitly marked
`NOT IMPLEMENTED`.

## Installation

Open PowerShell in this directory:

```powershell
.\scripts\setup.ps1
```

The setup script creates `.venv` with the available Python 3.12 interpreter,
installs the pinned dependencies, and runs a compile check. It does not
download or execute any application binary.

## Launch

```powershell
.\scripts\run.ps1
```

The application starts with no fabricated live values. Run an experiment from
**Simulation Control** or use the headless interface:

```powershell
.\.venv\Scripts\python.exe main.py --headless --experiment ec_bounce
```

Available headless experiments are `gr_collapse`, `ec_bounce`, `anisotropy`,
and `observational`.

## Tests and validation

```powershell
.\scripts\test.ps1
.\scripts\validate.ps1
```

Tests cover analytical GR fixtures, scaling laws, source-derived spin-fluid
terms, bounce-event logic, constraints, convergence, invalid inputs, SQLite
integrity, reproducible manifests, report generation, and export checks.

## Reproducibility

Each completed run receives a UUID and an export directory under
`data/experiments/<experiment-id>/` containing:

* `manifest.json` — model, equation source IDs, parameters, solver settings,
  software versions, validation outcomes, and result paths;
* `results.csv` and `results.npz` — numerical output;
* `report.md` — assumption-aware scientific report;
* `charts/*.png` — optional charts;
* `SHA256SUMS.txt` — checksums for exported files.

The manifest can be rerun:

```powershell
.\.venv\Scripts\python.exe main.py --headless --manifest path\to\manifest.json
```

All experiments use normalized geometrized units (`G = c = 1`) unless a
manifest states otherwise. The equations and limitations are documented in
`research/equation_provenance.md`, `research/assumptions.md`, and
`research/model_limitations.md`.

## Scientific interpretation policy

* A solver failure is recorded as a solver failure, not as a singularity.
* A numerical bounce candidate requires `H = 0`, positive acceleration, a
  positive scale factor, finite observables, and a constraint check.
* `PASS` means the specified numerical checks passed. It does not prove the
  physical hypothesis.
* Unsupported predictions receive `NOT IMPLEMENTED`.
* Results that change materially under refinement receive
  `NUMERICALLY UNSTABLE`.

## Project layout

The project follows the modular structure requested in the implementation
brief. The physics engine under `core/` is importable without opening the
desktop interface. `database/` stores metadata and references to result files;
large arrays are not placed in uncontrolled SQLite blobs.

## Git policy

The repository is local-only. No remote is configured and no push is performed
by the application or scripts. Review and commit changes manually.
