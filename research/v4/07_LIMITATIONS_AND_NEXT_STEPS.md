# Phase 4 — limitations, deferred work, and scientific verdict

## 1. What Phase 4 established

Within the explicitly declared model:

1. The source's homogeneous Tolman ansatz is algebraically equivalent to a
   closed FLRW interior on the monotonic radial patch.
2. A direct SymPy calculation reproduces the closed Einstein tensor and the
   constraint/acceleration equations.
3. The Phase 3 random-spin/Weyssenhoff closure is internally conserved for
   radiation with `rho proportional to a^-4` and `n_f proportional to a^-3`.
4. Constraint-consistent numerical integrations are reproducible across
   DOP853, RK45, and Radau.
5. Zero spin reaches the declared positive scale-factor floor and does not
   produce a finite spin-supported bounce.
6. Nonzero spin cases have converged lower turning points in the reduced
   homogeneous equations. The moderate case is classified
   `BOUNCE_CONFIRMED_WITHIN_MODEL` after solver and tolerance checks.
7. The center and one-patch radial geometry are regular for positive finite
   scale factor.
8. Local Misner–Sharp, null-expansion, and apparent-horizon diagnostics can
   be evaluated without calling them event horizons.

These are mathematical and numerical results for a specified effective
background. They are not empirical support.

## 2. What Phase 4 failed to establish

This phase did **not** establish:

* a general inhomogeneous Tolman solution;
* a rotating or shearing collapse;
* a physical SI or astrophysical calibration;
* a finite-pressure-free surface;
* a vacuum exterior;
* an Einstein–Cartan junction or shell condition;
* a global event horizon;
* a black-hole-to-baby-universe transition;
* that any black hole generates a universe;
* perturbation transfer, inflation, or observational compatibility.

The local numerical bounce cannot answer any of those questions.

## 3. Persistent limitations

### Matter closure

The code uses the random-spin/Weyssenhoff convention by deliberate Phase 3
choice. It does not derive a new action-level ensemble average and does not
implement the distinct minimally coupled Dirac-spinor branch.

### Homogeneity

The radial coordinate is a label in a homogeneous metric. No radial density
profile, shear, pressure gradient, rotation, or particle-production source
is evolved. Therefore the engine cannot test whether torsion dominates shear
in a realistic collapse.

### Boundary and causal structure

The selected surface has nonzero pressure and no specified exterior. A local
apparent horizon is not an event horizon. Full Riemann–Cartan distributional
boundary data are absent.

### Numerical diagnostics

The constraint is monitored but not projected. Finite-difference conservation
estimates become ill-conditioned when the source grows rapidly near the GR
floor; the exact reduced conservation identity is the acceptance check.
The positive floor is a declared model boundary, not a physical regulator.

### Units

All experiment values are normalized geometrized demonstrations. No value is
an SI density, temperature, fermion abundance, or black-hole mass.

## 4. GUI decision

No Phase 4 GUI page was added. The isolated engine, derivation, artifacts,
and validation suite were completed first, but the model still has unresolved
surface and causal semantics. Keeping the speculative prototype out of the
production PySide6 application avoids implying that a local interior result
is an established physical description and preserves the production UI
unchanged.

## 5. Strongest scientifically justified next step

The next step is not more parameter scanning. It is a written, reviewed
boundary/action specification that answers:

1. Which matter action and macroscopic averaging define the spin fluid?
2. What are the thermodynamic and fermion-number equations at a finite
   surface?
3. Is the surface pressure-free, radiating, layered, or a thin shell?
4. What are the Riemann–Cartan junction conditions for torsion and spin
   current?
5. What exterior and causal completion are being claimed?
6. Which shear/inhomogeneity variables must be evolved?

Only after those questions have equations and independent limits should a
radial Tolman or collapse-to-exterior prototype be considered. If the
specification cannot be made consistent, preserving the negative result is
the correct outcome.

## 6. Exact reproduction commands

```powershell
.\.venv\Scripts\python.exe research/v4/independent_closed_ec_derivation.py `
  --output research/v4/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v4/run_experiments.py `
  --output-dir research/v4/artifacts
.\.venv\Scripts\python.exe -m pytest research/v4/tests -q
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m compileall -q research/v4
```

The generated `sha256_manifest.json` records the artifact hashes for the
experiment run. Re-running the command regenerates the same experiment
families and records any platform/solver changes rather than hiding them.

## 7. Plain-English verdict

Phase 4 established that a closed, homogeneous, radiation-filled
Einstein–Cartan effective model using the audited random-spin convention can
be written down consistently and integrated with reproducible local
turning-point behavior. It did not establish that a black hole contains or
creates a universe, because the finite boundary, exterior, torsion junction,
and global causal structure were not specified. The strongest next step is a
reviewed boundary and matter specification, followed by an independently
validated inhomogeneous/shear model only if that specification exists.
