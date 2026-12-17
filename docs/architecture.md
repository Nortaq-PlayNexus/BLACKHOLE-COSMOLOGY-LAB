# Architecture

The project separates concerns:

* `core/equations` contains pure equation helpers;
* `core/models` contains state evolution and diagnostics;
* `core/solvers` owns `solve_ivp` configuration and event handling;
* `core/validation` classifies numerical outcomes;
* `core/experiments` creates configurations, runs models, and exports reports;
* `core/observables` contains published constraints and explicit unsupported
  statuses;
* `database` stores experiment metadata and file references;
* `app` is a thin PySide6 presentation layer;
* `visualisation` is supplementary and never substitutes for the numerical
  engine.

No GUI module is imported by the headless computation path.
