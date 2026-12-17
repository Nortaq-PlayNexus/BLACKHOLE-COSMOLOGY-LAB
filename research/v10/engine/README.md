# Phase 10 engine

`retrospective_calculations.py` is an audit engine, not a collapse solver.

It:

* reproduces the historical flat homogeneous radiation turning point with an
  independent DOP853 integration;
* tracks that trajectory across `x=2/9`, `x=1/2`, `W=0` and the turn;
* reconstructs the closed-FLRW turning-point algebra;
* tabulates the `w` family and the energy conditions;
* reconciles the separate spin branches without mixing coefficients;
* recomputes the Phase 5 trapped-slice diagnostics from saved radial CSV data;
* tabulates the Dirac branch.

Outputs are written to `research/v10/artifacts/` by the validation runner.
