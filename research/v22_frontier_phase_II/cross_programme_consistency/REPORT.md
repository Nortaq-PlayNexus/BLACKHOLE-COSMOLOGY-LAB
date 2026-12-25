# Cross-programme consistency

Independent consistency checks are recorded in `CONSISTENCY_REGISTER.json` and `independent_verification/PHASE_II_VERIFICATION_RESULTS.json`.

| ID | Pair | Status |
| --- | --- | --- |
| CP-01 | Action-derived transport vs phenomenological BHL transport | **CONTRADICTION_OPEN** — no complete action; algebraic action has no transport; derivative toy is second-order; Dirac vs Weyssenhoff spin-current symmetry differs |
| CP-02 | Stress-energy vs Hamiltonian constraints | **BLOCKED** — nonlinear constraint algebra not computed; only toy algebraic second-class elimination and flat free-Dirac Belinfante bridge |
| CP-03 | Spin-current conservation vs Noether identities | **BLOCKED** — no Weyssenhoff action/Noether identity; free Dirac flat-space partial only |
| CP-04 | Torsion elimination vs β-dependent interactions | **CONSISTENT_CONDITIONAL** — U-05a/b/c θ(β) verified; β=0/boundary/full NL open |
| CP-05 | Background vs perturbations | **PARTIAL_NOGO** — effective background reproduced; scalar c_s² pathological; tensor speed 1; full action perturbations blocked |
| CP-06 | Perturbations vs numerical evolution | **NOT_PERFORMED** — no nonlinear inhomogeneous solver; UV scalar instability obstructs effective class |
| CP-07 | Junction conditions vs bulk equations | **PARTIAL** — finite-jump formal conditions and K_[ab] torsion identity; δ spin layer gives δ² undefined; no full matching |
| CP-08 | Horizon regularity vs field equations | **OPEN** — vacuum spinless horizon locally torsion-free GR-like; spinning layer regularization open |

No result is accepted by one workstream merely because another assumes it: A1 no-go blocks B/D; A2 Dirac completion does not satisfy the Weyssenhoff current symmetry; C telegraph model is not derived from A; E δ² obstruction is not bypassed by finite-jump formal conditions.
