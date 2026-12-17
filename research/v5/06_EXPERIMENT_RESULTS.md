# Phase 5 — experiment results

**Model:** `V5-INHOMOGENEOUS-EC-INITIAL-DATA-1`

**Units:** normalized geometrized demonstrations; `G=c=hbar=1`

**Scientific scope:** one finite radial initial slice; no time evolution.

## 1. Reproduction

From the repository root:

```powershell
.\.venv\Scripts\python.exe research/v5/independent_spherical_derivation.py `
  --output research/v5/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v5/run_experiments.py `
  --output-dir research/v5/artifacts
.\.venv\Scripts\python.exe -m pytest research/v5/tests -q
```

The runner writes radial CSV profiles, compressed NPZ arrays, JSON
experiment/parameter summaries, a geometry chart, a reproduction command, and
`sha256_manifest.json`. It does not write time trajectories because no time
integrator exists in this phase.

## 2. Summary

| ID | Initial-data case | Classification | Trapped points | `min(chi)` |
|---|---|---|---:|---:|
| `V5-EXP-001` | homogeneous zero-spin GR | `PASS_WITH_LIMITATIONS` | 0 | `0.49999844` |
| `V5-EXP-002` | homogeneous EC | `PASS_WITH_LIMITATIONS` | 0 | `0.49999844` |
| `V5-EXP-003` | central density enhancement | `PASS_WITH_LIMITATIONS` | 0 | `0.48903764` |
| `V5-EXP-004` | fermion-number enhancement | `PASS_WITH_LIMITATIONS` | 0 | `0.50314313` |
| `V5-EXP-005` | spin-correction enhancement | `PASS_WITH_LIMITATIONS` | 0 | `0.50936063` |
| `V5-EXP-006` | velocity-profile sensitivity | `PASS_WITH_LIMITATIONS` | 0 | `0.49999917` |
| `V5-EXP-007` | pressure-gradient/lapse response | `PASS_WITH_LIMITATIONS` | 0 | `0.41749764` |
| `V5-EXP-008` | deliberate center stress | `FAIL` | 0 | `0.41748542` |
| `V5-EXP-009` | radial constraint audit | `PASS_WITH_LIMITATIONS` | 0 | `0.48903764` |
| `V5-EXP-010` | conservation/spin scalar audit | `PASS_WITH_LIMITATIONS` | 0 | `0.50314303` |
| `V5-EXP-011` | Misner–Sharp profile | `PASS_WITH_LIMITATIONS` | 0 | `0.48903761` |
| `V5-EXP-012` | trapped-surface feasibility | `PASS_WITH_LIMITATIONS` | 22 | `-0.04619995` |
| `V5-EXP-013` | apparent-horizon feasibility | `PASS_WITH_LIMITATIONS` | 22 | `-0.04619995` |
| `V5-EXP-014` | finite-surface taper | `PASS_WITH_LIMITATIONS` | 0 | `0.86337614` |
| `V5-EXP-015` | exterior-match feasibility | `PASS_WITH_LIMITATIONS` | 0 | `0.86337614` |
| `V5-EXP-016` | radial grid convergence | `PASS_WITH_LIMITATIONS` | 0 | `0.48903764` |
| `V5-EXP-017` | GR/homogeneous comparison | `PASS_WITH_LIMITATIONS` | 0 | `0.49999844` |
| `V5-EXP-018` | negative/model-domain cases | `FAIL` | 0 | case-dependent |

`PASS_WITH_LIMITATIONS` means that the declared initial-slice equations and
diagnostics passed. It does not mean that a collapse solution was evolved.

## 3. Constraint and conservation results

For the accepted 401-point profiles, the maximum absolute Hamiltonian
residuals are approximately `1e-11` to `6e-11`; the mixed radial-temporal
residual is zero by the explicitly checked initial construction. The radial
momentum residual is at floating-point roundoff after solving for the lapse.

The mass-profile finite-difference diagnostic is resolution-dependent:

| Grid points | Max mass residual | Surface mass |
|---:|---:|---:|
| 101 | `5.14e-5` | `0.1806598894` |
| 201 | `1.29e-5` | `0.1806539584` |
| 401 | `3.21e-6` | `0.1806524757` |
| 801 | `8.04e-7` | `0.1806521050` |

The scalar raw-number, effective-energy, and spin-correction identities are
zero within floating-point representation under the declared local closure.
Full spin-current transport remains `UNRESOLVED`.

## 4. Trapped and marginal diagnostics

`V5-EXP-012` and `V5-EXP-013` use a strong, smooth central-density
enhancement and an inward initial velocity profile. They produce 22 sampled
points with both future radial null expansions negative and
`min(chi)=-0.04619995`. This is evidence that the chosen initial-data
constraints can contain a local trapped region under the reduced closure.

It is **not** evidence of:

* a time-evolved collapse;
* a global event horizon;
* an exterior black hole;
* a bounce;
* a causally separate universe.

The event-horizon field is `NOT_IMPLEMENTED`.

## 5. Surface and negative results

The smooth taper in `V5-EXP-014` and `V5-EXP-015` has
`p_eff(r_surface)=0` and finite local metric data. This passes only a
necessary interior/taper test. The complete exterior match remains
`UNRESOLVED`.

`V5-EXP-018` preserves three negative cases:

1. a nonzero central density gradient and center velocity is `FAIL`;
2. a negative raw-density core is `OUTSIDE_MODEL_DOMAIN`;
3. a deliberately perturbed radial metric is rejected as a Hamiltonian
   constraint failure.

No negative case is relabelled a physical singularity.
