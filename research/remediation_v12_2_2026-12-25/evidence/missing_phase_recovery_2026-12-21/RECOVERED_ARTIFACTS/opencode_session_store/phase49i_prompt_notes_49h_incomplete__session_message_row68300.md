<!-- RECOVERED FROM OPENCODE SESSION STORE
target: phase49i_prompt_notes_49h_incomplete
phase: Phase 49H
kind: later_phase_note
source: sqlite session_message rowid 68300
session_id: ses_d7e9348b4ffecAguVeDDzOovZi
message_id: msg_29390a3800016Gwvi6A8IBsV75
timestamp_utc: 2026-12-20T13:07:39.565000+00:00
recovery_classification: R4
note: original stored content follows; nothing was reconstructed.
-->

# PHASE 49I — INDEPENDENT DERIVATION OF THE GENERAL DIVERGENCE AND SECOND-SPIN-DERIVATIVE COEFFICIENTS

**Repository:** `BLACKHOLE-COSMOLOGY-LAB`

**Previous phase:** Phase 49H attempted but not completed.

**Objective:** Complete the general product-rule expansion of the PBO derivative-spin tensor divergence and independently derive the exact coefficient operator acting on second derivatives of spin.

This phase is deliberately narrower than Phase 49H.

Do not attempt to calculate the generic residual rank, rank stratification or full local realizability until the general coefficient operator has been independently established.

## 1. PRESERVE THE REPOSITORY

Inspect Phases 49F, 49G and the attempted Phase 49H.

- Preserve all existing reports.
- Preserve all untracked files.
- Do not overwrite earlier calculations.
- Verify the Phase 49F matrix and Phase 49G restricted result.
- Do not represent Phase 49H as completed.
- Create a new additive directory:

`research/v49i_general_divergence_derivation/`

## 2. GENERAL TENSOR DERIVATION

Start with:

\[
D_{\mu\nu}
=-2c h^{\alpha\beta}
\nabla_\alpha(u_{(\mu}S_{\nu)\beta}),
\]

\[
h^{\alpha\beta}=g^{\alpha\beta}-u^\alpha u^\beta.
\]

Derive the complete expression:

\[
\nabla^\mu D_{\mu\nu}.
\]

Expand every product-rule term without imposing additional physical assumptions.

Define:

\[
A_{\mu\nu\alpha\beta}
=
\nabla_\alpha(u_{(\mu}S_{\nu)\beta}).
\]

Then:

\[
\nabla^\mu D_{\mu\nu}
=
-2c\left[
(\nabla^\mu h^{\alpha\beta})A_{\mu\nu\alpha\beta}
+h^{\alpha\beta}\nabla^\mu A_{\mu\nu\alpha\beta}
\right].
\]

Expand both terms fully.

Verify the derivative of the projector:

\[
\nabla_\mu h^{\alpha\beta}
=
-(\nabla_\mu u^\alpha)u^\beta
-u^\alpha(\nabla_\mu u^\beta).
\]

Maintain the declared metric signature and normalization.

## 3. ISOLATE SECOND DERIVATIVES OF SPIN

Define:

\[
H_{\lambda\alpha\rho\sigma}
=
\nabla_\lambda\nabla_\alpha S_{\rho\sigma}.
\]

Identify every occurrence of H in the complete divergence.

Derive the coefficient tensor explicitly.

Do not assume symmetry in the derivative indices.

Use:

\[
H_{[\lambda\alpha]\rho\sigma}
=
\frac12
[\nabla_\lambda,\nabla_\alpha]S_{\rho\sigma}.
\]

Apply the explicitly documented curvature convention.

Separate:

- Symmetric derivative-pair contributions.
- Curvature-determined antisymmetric derivative-pair contributions.
- First-derivative spin terms.
- First-derivative velocity terms.
- Second-derivative velocity terms.

Provide an independently checkable derivation of every contraction.

## 4. EXACT SYMBOLIC VERIFICATION

Use SymPy or another exact symbolic system.

Build an independent coefficient extractor.

Verify that:

1. The coefficient tensor reproduces every second-spin-derivative term.
2. No H contraction is omitted.
3. The spin-index antisymmetry is preserved.
4. The divergence index is correctly raised.
5. The curvature commutator signs agree with the declared convention.
6. The constant-velocity flat-spacetime specialization agrees with Phase 49G.

Do not use random numerical substitutions as proof of generic identities.

## 5. REQUIRED DELIVERABLES

Create:

- `phase49i_report.md`
- `general_divergence_expansion.md`
- `general_divergence.py`
- `h_coefficient_tensor.json`
- `independent_symbolic_verification.py`
- `assumptions_and_conventions.md`
- `test_log.txt`
- `unresolved_questions.md`

If a calculation remains incomplete, explicitly record the missing derivation.

Do not create fabricated coefficient tensors or incomplete files presented as finished.

## 6. CLASSIFICATION

Classify independently:

- Projector derivative: A/B/C/D.
- Complete product-rule expansion: A/B/C/D.
- General H coefficient tensor: A/B/C/D.
- Curvature commutator decomposition: A/B/C/D.
- Phase 49G specialization consistency: A/B/C/D.

Keep execution status separate from mathematical classification.

## 7. STOPPING CONDITION

Do not calculate the generic 30-dimensional residual divergence rank in this phase.

That is Phase 49J.

Do not attempt local realizability beyond checking the existing Phase 49G example.

Do not claim complete PBO conservation.

## 8. GIT SAFETY

- Additive changes only.
- Preserve history.
- Run tests before staging.
- Review all staged paths.
- No push.
- No publication.
- No Zenodo upload.
- No release modification.
- No destructive cleanup.

## 9. FINAL REPORT

Report the complete derived divergence, every H contraction, exact symbolic verification results, Phase 49G consistency, classifications, files created and remaining obstacles.

The purpose of Phase 49I is to establish the general mathematical operator on which all subsequent null-space and conservation calculations must depend.

A partial but independently verified derivation is preferable to an unsupported general result. 