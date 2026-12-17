# Phase 9 — independent verification

## 1. Audit design

`verification/independent_phase9_audit.py` is a standalone SymPy program.  It
imports no module from an earlier research phase and does not read a Phase 8
validation result.  It rebuilds each identity from its defining algebra.

The audit covers 27 checks in these groups:

| Group | Checks |
|---|---|
| Selected spin coefficient and second moment | coefficient identity; isotropic contraction |
| Conservation | number transport; spin transport; effective continuity |
| Principal symbol | general `q(n)` determinant; selected Weyssenhoff determinant |
| Acoustic domain | speed formula; reality equivalence; subluminality equivalence; `W>0` under the bound |
| Threshold behavior | threshold speed; flat-turn speed; effective density at the threshold |
| Parameter space | gap identity; strict no-overlap solution set |
| Energy conditions | WEC/NEC/SEC/DEC boundaries; causal bound versus NEC and SEC |
| Contraction | `x(a)` scaling derivative |
| Closed turn | causal and bounce `y` ranges |
| Dirac branch | principal determinant; sound speed; acceleration sign for `w>=0` |
| Geometry | FLRW `G^t_t` from the metric; acceleration identity from constraint plus conservation |
| Center and curvature | center transverse expansion; FLRW Ricci and Kretschmann at a turn |

Result:

```text
audit status: PASS
failed checks: []
check count: 27
```

The audit establishes symbolic identities only.  Its recorded scope excludes a
collapse solver, a spacetime trajectory, a horizon and an exterior.

## 2. Parameter-space cross-check

`engine/parameter_space.py` independently evaluates the same inequalities on a
grid of 51 values of `w` and 121 values of `x`.  It classifies each point and
writes both JSON and SVG.

Key outputs for radiation:

```text
causal bound:                 2/9
positive-acceleration point:  1/2
gap:                          5/18
c_s^2 at the threshold:       -5/3
```

No scanned point is both causal and accelerating for `0<=w<1`.

## 3. Test suites

The following were run in the Phase 9 worktree.

| Suite | Command | Result |
|---|---|---|
| Root / Phase 1 | `python -m pytest tests -q` | 24 passed |
| Phase 3 | `python -m pytest research/v3/tests -q` | 4 passed |
| Phase 4 | `python -m pytest research/v4/tests -q` | 14 passed |
| Phase 5 | `python -m pytest research/v5/tests -q` | 20 passed |
| Phase 6 | `PYTHONHASHSEED=0 python -m pytest research/v6/tests -q` | 5 passed |
| Phase 7 | `python -m pytest research/v7/tests -q` | 5 passed |
| Phase 8 | `python -m pytest research/v8/tests -q` | 5 passed |
| Phase 9 | `python -m pytest research/v9/tests -q` | 9 passed |

Total across the eight suites: **86 passed, 0 failed**.

The first unseeded Phase 6 rerun entered a long SymPy factorization in the
pre-existing covariant audit and was terminated after more than ten minutes of
CPU time.  Re-running the same unmodified suite with `PYTHONHASHSEED=0`
completed in 9.03 s with 5 passed.  This is recorded as a reproducible
hash-order-sensitive SymPy performance issue in the historical test, not as a
project regression and not as a Phase 9 failure.

The Phase 9 tests check:

* the independent audit passes and imports no historical validation;
* all 17 register entries have the required fields and honest statuses;
* no parameter point is both causal and accelerating;
* the threshold and flat-turn sound speeds;
* the Dirac acceleration coefficient is positive for `w>=0`;
* contraction increases `x` for `0<=w<1`;
* closed-turn ranges do not overlap;
* the generated result records no solver or trajectory;
* the SHA-256 manifest matches the artifacts.

## 4. Environment

```text
python:  3.12.10
platform: Windows-11-10.0.26300-SP0
sympy:   1.14.0
numpy:   2.5.4
scipy:   1.18.1
pytest:  9.2.0
```

`python -m pip check` reports one pre-existing environment conflict:

```text
transformers 4.57.6 has requirement huggingface-hub<1.0,>=0.34.0,
but you have huggingface-hub 1.33.0.
```

This is not caused by Phase 9 and no unrelated ML dependency was changed.  The
missing GUI dependency `pyqtgraph` was installed at its pinned version
`0.13.7` during the Phase 8/9 validation work so that the root suite could run.

`python -m compileall -q .` completed successfully.

## 5. Artifact hashes

The Phase 9 SHA-256 manifest is generated after all other Phase 9 artifacts.
It records every file under `research/v9/` except Python caches and the
manifest itself.  The Phase 9 test suite re-verifies every recorded size and
digest.

```text
manifest: research/v9/artifacts/sha256_manifest.json
result:   PASS (verified by test_sha256_manifest_matches_files)
```

## 6. Preservation

| Check | Result |
|---|---|
| Phase 8 31-file manifest | PASS, zero hash failures |
| Zenodo 14-file byte receipt | PASS, zero hash failures |
| Tracked diff outside `research/v9/` since `5c7a13a` | empty |
| Untracked/modified files outside `research/v9/` and `research/zenodo/` | empty |
| Historical research modified | no |
| Production code modified | no |
| Zenodo files modified | no |
| Push or publication | no |

The only untracked material remaining outside the new Phase 9 directory is the
pre-existing `research/zenodo/` directory, which is deliberately preserved.

## 7. Limits of this verification

The audit verifies algebra, not a dynamical solution.  It does not verify:

* full Einstein–Cartan characteristic speeds;
* an inhomogeneous bounce;
* singularity avoidance;
* a horizon or exterior;
* a baby-universe interpretation.

Those remain blocked for the reasons recorded in the Phase 9 register and
final decision.
