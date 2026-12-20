# Phase 12 — repository recovery and scope

## 1. Repository identity

```text
working directory: C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB
repository:        BLACKHOLE-COSMOLOGY-LAB
starting branch:   research/v11-weyssenhoff-principal-symbol
starting HEAD:     7ce9739
new branch:        research/v12-spin-covariance-acoustic-coupling
remotes:           none configured
tags:              none
```

`7ce9739` exists and is an ancestor of the Phase 12 HEAD. The Phase 11 implementation is present in `research/v11/`.

## 2. Historical material located

```text
research/v2/  Phase 2 independent audit
research/v3/  source reconciliation
research/v4/  homogeneous Tolman prototype
research/v5/  spherical initial data
research/v6/  covariant closure audit
research/v7/  conditional statistical reduction
research/v8/  dynamical gate
research/v9/  causal-bounce investigation
research/v10/ full retrospective audit
research/v11/ derivative-spin principal-symbol audit
```

The Phase 8, 9, 10 and 11 manifests exist. The pre-Phase 12 preservation receipt is `artifacts/preservation_pre_receipt.json`.

## 3. Comparison with the published record

The user-supplied starting record is `https://zenodo.org/records/25367373` (version 7.0.0, Phase 10). Phase 11 was completed locally after that publication and is not part of record 25367373. The local Phase 11 commit is `7ce9739`.

No claim is made that the published record already contains Phase 11 or Phase 12.

## 4. Scope

Phase 12 asks whether finite spin variance or anisotropic spin covariance modifies the acoustic principal symbol of the Weyssenhoff fluid when the mean spin is zero.

It is:

* an independent reconstruction of the Phase 11 structural result;
* an algebraic and principal-symbol analysis of the spin covariance;
* a positivity and strong-hyperbolicity audit;
* a documentation of negative controls and unresolved closure issues.

It is not:

* a full Einstein–Cartan collapse solver;
* a derivation of a unique Weyssenhoff action;
* a proof of a regular bounce, black-hole interior or baby universe;
* a numerical spacetime integration.

## 5. Preservation

All new work is under `research/v12/`. No historical report, production file, manifest or Zenodo file is modified. The final validation compares the Phase 8-11 manifests and the Zenodo receipt with the starting state and records an empty tracked diff outside `research/v12/`.

## 6. Starting-state verification

The Phase 11 handoff claims were checked against the actual repository:

| Claim | Result |
|---|---|
| Branch `research/v11-weyssenhoff-principal-symbol` | present before branching |
| Commit `7ce9739` | present |
| Phase 11 decision CONDITIONAL | present in `research/v11/06_FINAL_SCIENTIFIC_DECISION.md` |
| Phase 11 audit 11 checks | present in `research/v11/artifacts/independent_phase11_audit.json` |
| Phase 11 tests 5 passed | present in the Phase 11 record |
| 101 total tests | consistent with the recorded suite totals |
| Phase 11 manifest 24 files | present |
| Nothing pushed or published | no remote is configured; consistent |

The Phase 11 claims are therefore treated as verified handoff evidence, not as assumptions.
