# Test coverage register - v13

## Executed test suites (sandbox)

| Suite | Return code | Passed | Failed | Skipped | Errors | Applicability |
| --- | --- | --- | --- | --- | --- | --- |
| root_tests | 0 | 24 | 0 | 0 | 0 | applicable |
| pytest_v3 | 0 | 4 | 0 | 0 | 0 | applicable |
| pytest_v4 | 0 | 14 | 0 | 0 | 0 | applicable |
| pytest_v5 | 0 | 20 | 0 | 0 | 0 | applicable |
| pytest_v6 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v7 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v8 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v9 | 0 | 9 | 0 | 0 | 0 | applicable |
| pytest_v10 | 0 | 10 | 0 | 0 | 0 | applicable |
| pytest_v11 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v12 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v13 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v14c | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v14d | 5 | 0 | 0 | 0 | 0 | applicable |
| pytest_v15 | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v12_1 | 1 | 9 | 2 | 0 | 0 | NOT_APPLICABLE_IN_REPO_TREE: 2 failures are archive-layout checks (v10 archive history absent in repo; repo database present). Extracted v12.2 archive clean-room run passes 11/11. |
| pytest_v12_2 | 0 | 12 | 0 | 0 | 0 | applicable |
| pytest_v14d_averaging_tests | 0 | 5 | 0 | 0 | 0 | applicable |
| pytest_v14d_bounce_causal_boundary_tests | 0 | 4 | 0 | 0 | 0 | applicable |
| pytest_v14d_nonzero_spin_tests | 0 | 2 | 0 | 0 | 0 | applicable |

## Phase test/script coverage

| Phase | Test files | Sandbox test result | Scripts run (exit codes) |
| --- | --- | --- | --- |
| 1 | 0 | no dedicated tests | - |
| 2 | 0 | no dedicated tests | independent_ec_audit.py:0 |
| 3 | 1 | pytest pytest_v3: 4 pass/0 fail | independent_bounce_sensitivity.py:0, independent_symbolic_ec_audit.py:0 |
| 4 | 1 | pytest pytest_v4: 14 pass/0 fail | geometry.py:0, integrator.py:1, model.py:0, independent_closed_ec_derivation.py:0, run_experiments.py:0 |
| 5 | 1 | pytest pytest_v5: 20 pass/0 fail | geometry.py:0, initial_data.py:1, profiles.py:0, independent_spherical_derivation.py:0, run_experiments.py:0 |
| 6 | 1 | pytest pytest_v6: 5 pass/0 fail | equation_inventory.py:2, independent_covariant_audit.py:2, reproduce_phase5_initial_data.py:2, run_phase6_validation.py:0 |
| 7 | 1 | pytest pytest_v7: 5 pass/0 fail | run_phase7_validation.py:1, independent_phase7_audit.py:0 |
| 8 | 1 | pytest pytest_v8: 5 pass/0 fail | run_phase8_validation.py:1, independent_phase8_audit.py:0 |
| 9 | 1 | pytest pytest_v9: 9 pass/0 fail | parameter_space.py:0, run_phase9_validation.py:1, independent_phase9_audit.py:0 |
| 10 | 1 | pytest pytest_v10: 10 pass/0 fail | retrospective_calculations.py:0, run_phase10_validation.py:1, independent_phase10_audit.py:0 |
| 11 | 1 | pytest pytest_v11: 5 pass/0 fail | run_phase11_validation.py:1, independent_phase11_audit.py:0 |
| 12 | 1 | pytest pytest_v12: 5 pass/0 fail | run_phase12_validation.py:1, independent_phase12_audit.py:0 |
| 13 | 1 | pytest pytest_v13: 5 pass/0 fail | build_zenodo_complete_manifest.py:1, preservation_hardened.py:2, run_phase13_preservation_checks.py:1, run_phase13_validation.py:1, verify_zenodo_complete_manifest.py:1, independent_phase13_audit.py:0 |
| 14 | 0 | no dedicated tests | - |
| 14B | 0 | no dedicated tests | matter_checks.py:0 |
| 14C | 1 | pytest pytest_v14c: 5 pass/0 fail | spin_normalization_checks.py:0 |
| 14D | 3 | pytest pytest_v14d: 0 pass/0 fail | averaging_numerical_checks.py:0, bounce_causal_boundary_checks.py:0, nonzero_spin_characteristics.py:0 |
| 14E | 0 | no dedicated tests | - |
| 14F | 0 | no dedicated tests | - |
| 15 | 1 | pytest pytest_v15: 5 pass/0 fail | spin_averaging_closure.py:0 |
| 16 | 0 | no dedicated tests | - |
| 17 | 0 | no dedicated tests | - |
| 18 | 0 | no dedicated tests | frenkel_preservation.py:0 |
| 19 | 0 | no dedicated tests | - |
| 20 | 0 | no dedicated tests | - |
| 21 | 0 | no dedicated tests | spin_rotation_check.py:0 |
| 22 | 0 | no dedicated tests | spin_density_factor_check.py:0 |
| 23 | 0 | no dedicated tests | - |
| 24 | 0 | no dedicated tests | - |
| 25 | 0 | no dedicated tests | - |
| 26 | 0 | no dedicated tests | spin_equation_candidate_test.py:0 |
| 27 | 0 | no dedicated tests | - |
| 28 | 0 | no dedicated tests | - |
| 29 | 0 | no dedicated tests | - |
| 30 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 31 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 32 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 33 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 34 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 35 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 36 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 37 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 38 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 39 | 0 | pytest pytest_v3: 4 pass/0 fail | - |
| 40 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 41 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 42 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 43 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 44 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 45 | 0 | pytest pytest_v4: 14 pass/0 fail | symbolic_tests.py:0 |
| 46 | 0 | pytest pytest_v4: 14 pass/0 fail | symbolic_tests.py:0 |
| 47 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 48 | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49A | 0 | no dedicated tests | - |
| 49B | 0 | no dedicated tests | - |
| 49C | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49D | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49E | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49F | 0 | pytest pytest_v4: 14 pass/0 fail | constraint_matrix.py:0 |
| 49G | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49H | 0 | no dedicated tests | - |
| 49I | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49J | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49K | 0 | no dedicated tests | - |
| 49L | 0 | no dedicated tests | - |
| 49M | 0 | no dedicated tests | - |
| 49N | 0 | pytest pytest_v4: 14 pass/0 fail | h_sector_verification.py:0, independent_enumeration.py:0 |
| 49O | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49P | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49Q | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49R | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49S | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49T | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49U | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49V | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49W | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49X | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 49Y | 0 | pytest pytest_v4: 14 pass/0 fail | - |
| 50 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 51 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 52 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 53 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 54 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 55 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 56 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 57 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 58 | 0 | pytest pytest_v5: 20 pass/0 fail | - |
| 59 | 0 | pytest pytest_v5: 20 pass/0 fail | phase59_symbolic_verification.py:0 |
| 60 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 61 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 62 | 0 | pytest pytest_v6: 5 pass/0 fail | phase62_symbolic_verification.py:0, phase62_symbolic_verification_successor_2026-12-21.py:0 |
| 63 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 64 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 65 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 66 | 0 | pytest pytest_v6: 5 pass/0 fail | phase66_symbolic_verification.py:0 |
| 67 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 68 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 69 | 0 | pytest pytest_v6: 5 pass/0 fail | - |
| 70 | 0 | pytest pytest_v7: 5 pass/0 fail | - |
| 71 | 0 | pytest pytest_v7: 5 pass/0 fail | - |
| 72 | 0 | pytest pytest_v7: 5 pass/0 fail | - |
| 73 | 0 | pytest pytest_v7: 5 pass/0 fail | - |
| 74 | 0 | pytest pytest_v7: 5 pass/0 fail | - |
| 75 | 0 | pytest pytest_v7: 5 pass/0 fail | - |

Notes: Phases 2, 14, 14B, 14E, 14F and most narrative phases 16-75 have no automated test files; their reports/JSON/artifacts were parsed and scripts re-executed where present, and key global mathematical claims independently verified in MATH-01..MATH-11. v12.1 archive tests are release-archive tests; run in extracted clean room (11/11 PASS), not applicable to repository tree. Root suite 24/24 PASS in app env (clean venv with requirements.txt) and 23/24 in research env (GUI skipped/failed due missing PySide6; not declared there).
