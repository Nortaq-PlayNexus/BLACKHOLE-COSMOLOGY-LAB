# U-05a workspace — Holst/Barbero–Immirzi torsion elimination

This additive workspace continues the open U-05 programme of BLACKHOLE COSMOLOGY LAB v13.0.0. It does not modify any published archive, candidate, historical phase report, database or earlier workspace.

**Main result:** in algebraic Einstein–Cartan gravity, adding the Holst term with parameter `beta` multiplies the torsion-eliminated Weyssenhoff spin-fluid and Dirac axial-current terms by

```text
theta(beta) = beta^2 / (1 + beta^2).
```

Consequently the project's minimal-EC baseline `alpha0 = kappa (hbar c)^2 / 32` is the `beta -> infinity` limit; for finite `beta`, `alpha(beta) = theta(beta) alpha0` and the flat-radiation bounce scale changes as `a_b(beta) = sqrt(theta(beta)) a_b(infinity)`.

This resolves only the Holst-action part of U-05 (**U-05a**, conditional B). U-05 remains PARTIAL/NOT_RESOLVED overall; see `REPORT.md` §6.

## Files

| File | Purpose |
| --- | --- |
| `REPORT.md` | Derivation, independent verification results, mapping to project coefficients, bounce scaling and remaining limitations |
| `SOURCE_REGISTER.md` | Primary sources, arXiv URLs, PDF SHA-256 hashes and equations used |
| `scripts/verify_holst_elimination.py` | Path-free 24-component direct computation of `R(Gamma)`, Holst pseudoscalar, torsion elimination and effective action |
| `tests/test_holst_elimination.py` | Regression tests for spin, Dirac, cross, limits, swapped-channel null control, bounce scaling and project mapping |
| `validation/HOLST_ELIMINATION_RESULTS.json` | Machine-readable verification output |
| `validation/pytest_holst.log` | Test log |

## Reproduce

From the repository root (or any clean extraction containing this workspace):

```text
python -B -X utf8 research/v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v14_u05_holst_torsion_elimination/tests
```

No network access, database or external file is required; source PDFs are only referenced by URL/hash and are not redistributed here.

## Claim boundary

The workspace establishes a conditional algebraic result for a specified Einstein–Cartan + Holst action with standard Weyssenhoff and minimal Dirac couplings. It does not derive a fundamental fluid action, select the micro-average, fix the Barbero–Immirzi parameter, complete the Noether/energy-momentum bridge, or provide an inhomogeneous/black-hole-interior solution. Not peer-reviewed.
