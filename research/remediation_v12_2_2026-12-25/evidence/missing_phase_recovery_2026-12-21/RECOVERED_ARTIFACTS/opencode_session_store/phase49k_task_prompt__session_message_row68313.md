<!-- RECOVERED FROM OPENCODE SESSION STORE
target: phase49k_task_prompt
phase: Phase 49K
kind: task_prompt
source: sqlite session_message rowid 68313
session_id: ses_d7e9348b4ffecAguVeDDzOovZi
message_id: msg_2939373a4001lVCYmfYl9shVly
timestamp_utc: 2026-12-20T13:10:43.924000+00:00
recovery_classification: R4
note: original stored content follows; nothing was reconstructed.
-->

# PHASE 49K — MACHINE-VERIFIED GENERAL DIVERGENCE AND EXACT RESIDUAL MAP

**Repository:** `BLACKHOLE-COSMOLOGY-LAB`

**Previous phases:** 49F–49J.

**Objective:** Convert the independently derived general H coefficient operator into an executable exact tensor calculation, complete the divergence expansion, and construct the exact divergence map needed for the residual null-space investigation.

## 1. PRESERVE

Inspect Phases 49F–49J.

Preserve every existing report and script.

Do not overwrite earlier results.

Verify the Phase 49F constraint matrix and retain the Phase 49G restricted result as a separate benchmark.

Create:

`research/v49k_machine_verified_divergence/`

## 2. COMPLETE THE GENERAL DIVERGENCE

Start from:

\[
D_{\mu\nu}
=-2c h^{\alpha\beta}
\nabla_\alpha(u_{(\mu}S_{\nu)\beta}).
\]

Derive and implement the complete:

\[
\nabla^\mu D_{\mu\nu}.
\]

Include all projector, velocity, spin, mixed-derivative and curvature terms.

Do not assume constant velocity, flat spacetime, homogeneity or isotropy.

Retain the complete second-spin-derivative operator:

\[
\mathcal L_\nu(H)
=
-c h^{\alpha\beta}
\left[
u^\lambda H_{\lambda\alpha\nu\beta}
+
u_\nu g^{\mu\lambda}H_{\lambda\alpha\mu\beta}
\right].
\]

Independently verify this coefficient from the original tensor definition.

## 3. CURVATURE SUBSTITUTION

Apply the Phase 49C commutator convention:

\[
H_{[\lambda\alpha]\rho\sigma}
=
-\frac12
\left(
R^\tau{}_{\rho\lambda\alpha}S_{\tau\sigma}
+
R^\tau{}_{\sigma\lambda\alpha}S_{\rho\tau}
\right).
\]

Substitute this into the complete H operator.

Separate the symmetric derivative-pair freedom from curvature-controlled terms.

Check the resulting expression against the Riemann symmetries and Bianchi identities.

## 4. EXACT CONSTRAINT RECONSTRUCTION

Independently reconstruct the twice-differentiated Frenkel constraints.

Do not simply import the hand-encoded Phase 49F matrix.

Start with:

\[
u^\rho S_{\rho\sigma}=0.
\]

Differentiate twice using the full product rule.

Retain all terms involving derivatives of velocity and spin.

Identify exactly which equations constrain the second-spin-derivative components.

Compare the independently derived system against the Phase 49F matrix.

If the matrix differs, investigate and document the discrepancy.

Only construct a residual null-space basis after this comparison.

## 5. GENERAL DIVERGENCE MAP

Construct the exact linear map acting on the independently verified residual second-derivative space.

Calculate:

- Matrix dimensions.
- Exact rational or symbolic rank.
- Nullity.
- Explicit kernel basis.
- Explicit nonzero divergence-producing directions.

If lower-order data enter the map, retain them as symbolic parameters.

Do not replace generic symbolic data with random numerical values.

Do not claim a generic rank unless it is supported by exact symbolic reasoning, nonzero minors and appropriate rank bounds.

## 6. INDEPENDENT VERIFICATION

Use a separate implementation strategy.

Verify:

- Full product-rule expansion.
- H coefficient extraction.
- Curvature commutator.
- Twice-differentiated Frenkel constraints.
- Matrix reconstruction.
- Null-space basis.
- Divergence-map rank.
- Phase 49G specialization.

Use exact arithmetic.

Random numerical tests may be supplementary but cannot establish generic identities or rank.

## 7. LOCAL REALIZABILITY

Do not claim that formal residual directions are realizable merely because they belong to the matrix null space.

Check explicit local smooth-field examples.

Preserve the distinction between:

A. Formal algebraic freedom.

B. Local smooth-field realizability.

C. Dynamical admissibility.

Full realizability may remain unresolved.

## 8. DELIVERABLES

Create:

- `phase49k_report.md`
- `complete_divergence.py`
- `complete_divergence.md`
- `curvature_substitution.py`
- `frenkel_constraint_reconstruction.py`
- `independent_constraint_matrix.json`
- `residual_nullspace_basis.json`
- `general_divergence_map.py`
- `general_rank_results.json`
- `independent_verification.py`
- `test_log.txt`
- `assumptions_and_conventions.md`
- `unresolved_questions.md`

Do not fabricate unfinished calculations.

## 9. CLASSIFICATION

Classify independently:

1. Complete divergence expansion.
2. General H coefficient.
3. Curvature substitution.
4. Independent Frenkel constraint reconstruction.
5. Residual dimension.
6. General divergence-map rank.
7. Kernel dimension.
8. Local realizability.
9. Dynamical admissibility.
10. Complete PBO conservation.

Use A/B/C/D.

A successful execution is not proof that the encoded mathematics is correct.

## 10. REPOSITORY SAFETY

Additive changes only.

Preserve history and unrelated untracked files.

Run tests before staging.

Review staged paths and diffs.

No push, publication, Zenodo upload, release modification or destructive cleanup.

## 11. FINAL REPORT

Provide the exact expressions, matrix dimensions, ranks, nullity, explicit basis results, verification logs, classifications and remaining obstacles.

If the calculation cannot be completed, report the exact point of failure.

**Central question:**

Does the independently reconstructed Frenkel-compatible second-derivative space contain divergence-relevant freedom under general admissible geometric conditions?

Do not force a positive or negative answer.

An exact contradiction, reduced rank or unresolved result is acceptable.

No push, publication, Zenodo upload or release modification. 