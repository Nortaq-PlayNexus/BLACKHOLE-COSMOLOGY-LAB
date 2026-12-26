# Action completeness verdict (C25)

## Direct answer

**No.** The v28 material-tetrad/Cosserat candidate is **not** a complete variational theory and does **not** pass the C25 action acceptance gate. Workstreams D–G cannot legitimately begin on the basis of this candidate.

The candidate passes only a restricted structural screening (a first-order material-orientation kinetic term exists and is not the transport-free algebraic action of A1) and the independent numerical validation of the audit itself (C24). Its variational derivation contains the corrections A–E recorded in `CORRECTION_REGISTER.md`; as written it has an incorrect `δΩ` sign, misses boost/spatial-connection/connection variation terms, double-counts torsion with `α=1/2`, leaves `H_spin`, the fluid current action/multipliers and boundary terms unspecified, and does not establish Weyssenhoff/Dirac limits, full constraints/DOF, stability/hyperbolicity or a curved Noether/Belinfante theorem.

## What the action does establish (restricted scope)

1. **Existence of a first-order spin–triad structure.** The kinetic term `(1/2)S^{ij}Ω_ij` is linear in the triad velocity along `u`; it is not purely algebraic in `S`, unlike the A1 obstruction. The spin-density variation gives an algebraic constitutive equation and the triad variation gives first-order transport (`CONSTITUTIVE_AND_LIMITS.md`).
2. **Kinematic Frenkel on the triad constraint surface.** `Σ^{μν}=e_i^μe_j^νS^{ij}` with `e_i·u=0` satisfies `Σ^{μν}u_ν=0`, provided the triad metric sign is corrected to `e_i·e_j=-δ_ij`.
3. **Exact torsion-source identity.** `(1/2)S^{ij}Ω^K_ij=(1/2)Σ^{μν}u^λK_{μλν}`. This allows a non-double-counted embedding of the kinetic term into U-05a at `α=0` and gives the correct `q_min` normalization in the ideal Weyssenhoff limit under `H_spin=0`.
4. **Algebraic Cartan–Holst elimination** for `β≠0`, with the U-05a `A(β)` operator, established limits, and Workstream-B cancellation persisting for the corrected source. With `α=0` on a closed/fixed-boundary manifold the torsion equation is identical to U-05a; with `α=1/2` retained it is not.
5. **Reduced spin–triad constraint count:** six second-class constraints, no first-class constraints in the reduced SO(3) sector, three physical rotational DOF (`CONSTRAINT_AND_DOF_ANALYSIS.md`).
6. **Constitutive classification:** quadratic and nonlinear isotropic energies give only parallel transport/dilution; anisotropic energy with a body-fixed direction gives precession; stability depends on parameters (biaxial saddle can grow).

## Why the candidate fails acceptance

| Requirement | Status | Reason |
| --- | --- | --- |
| Complete variables/fluid current/multipliers | FAIL | v28 omits `J^μ`, `φ`, explicit multipliers and boundary prescription; reference completion is audit-only |
| Correct constrained variation | FAIL | provisional `δΩ=D_uη+[Ω,η]` wrong (20/20 tests); transport sign/expansion corrected |
| Non-double-counted torsion | FAIL as written | kinetic + `L_Σ(α=1/2)` gives `2T_U` and `4q`; needs `α=0` or renormalization |
| Cartan equation identical | FAIL/conditional | identical only after `α=0` on closed/fixed boundary; otherwise source doubled |
| Constitutive closure | FAIL | `H_spin(S,n)` not determined; preferred `m` undrived |
| Weyssenhoff limit | CONDITIONAL only | only `α=0`, `H_spin=0`, ideal torsion/closed boundary |
| Dirac limit | FAIL/OPEN | no controlled coarse-graining; current representation mismatch (`1/√3` vs totally antisymmetric) |
| Noether/Belinfante curved completion | OPEN/CONDITIONAL | flat-space algebra verified; Weyssenhoff double divergence nonzero; curved RC identity open |
| Full constraint/DOF closure | OPEN | reduced sector only; fluid/gravity/connection first-class constraints not counted |
| Stability/hyperbolicity | FAIL/OPEN | reduced zero modes, Hamiltonian sign failures, biaxial saddle real growth; full principal symbol not solved |
| Alternative action comparison | OPEN | not exhaustively compared |
| Independent numerical validation | PASS | audit scripts/tests pass with preserved negative controls; does not imply physical acceptance |

Allowed statuses used: `PASS / CONDITIONAL / FAIL / OPEN / NOT APPLICABLE`. Full machine-readable table: `GATE_MATRIX.json`.

## What would be needed for a legitimate complete action

A future candidate would need at minimum:
1. a fully specified matter action including `H_spin(S,n)` (or a derived microphysical closure), fluid current action and equation of state, and explicit constraint multipliers;
2. a corrected constrained variation with the complete material-frame connection (including boost/spatial-connection/connection terms) and a choice avoiding the torsion double counting (`α=0` or a consistently defined independent coupling);
3. a Dirac coarse-graining map or an explicit statement that the fluid is purely effective/phenomenological with derived parameters (not a fundamental Dirac reduction);
4. curved-spacetime canonical/Hilbert stress, local Lorentz and diffeomorphism Noether identities, and a conserved symmetric Belinfante–Rosenfeld tensor (or explicit spin-contact completion);
5. full Dirac–Bergmann analysis of matter+gravity+connection with first-/second-class separation and a physical DOF count;
6. nonlinear constraint closure and at least a controlled principal-symbol/stability analysis on Minkowski, homogeneous finite-spin and cosmological backgrounds, with causal characteristic speeds;
7. boundary/Nieh–Yan prescription and, for any claimed Weyssenhoff/Dirac limit, verification that the limit is not merely a special tuning (`α=0,H=0`).

No such completion is claimed here.

## Verdict on Workstreams D–G

- **D (nonlinear EC constraint brackets / full DOF count):** blocked; full action/constraints not established.
- **E (action-derived non-ideal transport/perturbations):** blocked; `H_spin` and fluid/current closure absent; no full action-derived perturbation operator.
- **F (full inhomogeneous EC bounce):** blocked; no consistent complete spinning-fluid action or nonlinear background solution.
- **G (horizon/interior/junction):** blocked; no regularization-independent boundary/junction prescription; U-05c boundary term remains conditional.

**Final action verdict:** `INCOMPLETE / FAIL C25`; no publication occurred.
