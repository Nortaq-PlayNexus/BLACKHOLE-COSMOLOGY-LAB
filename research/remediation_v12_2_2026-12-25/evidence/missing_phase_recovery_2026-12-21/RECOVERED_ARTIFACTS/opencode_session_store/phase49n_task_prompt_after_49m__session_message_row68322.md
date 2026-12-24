<!-- RECOVERED FROM OPENCODE SESSION STORE
target: phase49n_task_prompt_after_49m
phase: Phase 49M
kind: later_phase_prompt
source: sqlite session_message rowid 68322
session_id: ses_d7e9348b4ffecAguVeDDzOovZi
message_id: msg_2939839bb001pcdYUZYZqx5pGX
timestamp_utc: 2026-12-20T13:15:56.770000+00:00
recovery_classification: R4
note: original stored content follows; nothing was reconstructed.
-->

# PHASE 49N — MINIMAL EXECUTABLE H-SECTOR VERIFICATION

## Objective

Write and execute a standalone exact-arithmetic Python program that independently constructs the formal H-sector constraint matrix implied by the twice-differentiated Frenkel identity.

This phase has one primary success condition:

**Produce an executable, independently enumerated rational matrix whose exact rank is 30 and whose exact nullity is 30, or demonstrate that this claim is false.**

Do not attempt the full curvature or dynamical problem in this phase.

## 1. Preservation

- Inspect Phases 49F–49M.
- Preserve all existing files and reports.
- Record initial Git status and branch.
- Create `research/v49n_minimal_h_sector_verification/`.
- Add files only.
- No commit, push, Zenodo upload, publication or release modification.
- Do not delete, reset, clean or overwrite anything.

## 2. Explicit mathematical input

Use the formal H-sector identity:

\[
u^\nu H_{(\mu\alpha)\nu\beta}=0
\]

with the pointwise tetrad:

\[
u^a=(1,0,0,0).
\]

Therefore:

\[
H_{(\mu\alpha)0\beta}=0.
\]

For \(\beta=0\), record the identity separately.

For each spatial \(\beta=j\), generate the constraints for every independent symmetric derivative pair:

\[
(\mu\alpha)\in
\{00,01,02,03,11,12,13,22,23,33\}.
\]

There are three spatial values of \(j\).

Do not hard-code the expected matrix. Generate it from independently enumerated tensor components and the stated identity.

## 3. Exact program

Write a standalone Python program using integer or rational arithmetic.

It must:

1. Enumerate the 60 H-sector unknowns.
2. Enumerate the equations from the tensor identity.
3. Construct the coefficient matrix.
4. Compute exact rank and nullity.
5. Generate an explicit rational null-space basis.
6. Verify every null-space vector by exact matrix multiplication.
7. Verify basis independence.
8. Print and save dimensions, rank, nullity and component labels.
9. Exit unsuccessfully if any expected identity or verification fails.

Use SymPy only if installed and record its version. Do not silently substitute floating-point linear algebra.

## 4. Independent enumeration

Create a second implementation that generates the unknown-component labels and constraints through a different enumeration strategy.

It must not import or reuse the first program's generated matrix.

Compare:

- component counts;
- equation counts;
- matrix dimensions;
- exact rank;
- exact nullity;
- null-space dimension;
- component-level constraint agreement.

## 5. Tests

Include tests that deliberately check:

- spin-index antisymmetry;
- symmetric derivative-pair enumeration;
- uniqueness of all component labels;
- no duplicate constraints;
- exact matrix rank;
- exact nullity;
- every null-space vector satisfies the constraints;
- both implementations agree.

## 6. Required files

- `phase49n_report.md`
- `h_sector_verification.py`
- `independent_enumeration.py`
- `constraint_matrix.json`
- `nullspace_basis.json`
- `component_inventory.json`
- `test_log.txt`
- `assumptions_and_scope.md`

Do not claim that this phase reconstructs the complete twice-differentiated identity. It verifies only the formal H-sector consequence under the explicitly stated assumptions.

## 7. Classification

Classify:

- H-sector identity under stated assumptions.
- Component enumeration.
- Exact matrix construction.
- Exact rank.
- Exact nullity.
- Rational null-space basis.
- Independent implementation agreement.

Use A/B/C/D and explain every assumption.

Keep execution status separate from scientific classification.

## 8. Stopping condition

If the program runs and independently verifies rank 30 and nullity 30, stop.

Do not expand into curvature, lower-order source terms, local realizability, transport equations or cosmology.

If it fails, preserve the failure output and identify the first incorrect assumption or calculation.

Review the final Git diff and status. No commit or push. 