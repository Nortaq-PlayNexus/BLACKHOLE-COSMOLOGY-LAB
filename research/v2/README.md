# Research Phase 2 artifacts

This directory contains audit material for
`research/v2-independent-validation`. It is intentionally separate from the
v1 numerical engine.

* `PHASE2_AUDIT_REPORT.md` — source reconciliation, independent derivation,
  numerical reproduction, Tolman feasibility analysis, matching assessment,
  and perturbation/observational roadmap.
* `independent_ec_audit.py` — direct SciPy reproduction that does not import
  `core`.
* `audit_artifacts/independent_ec_reproduction.json` — generated output from
  the independent script.

No full Tolman implementation or perturbation solver is included in this
audit phase.
