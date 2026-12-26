# v29 — Cosserat / material-tetrad full variational audit (C15–C25)

**Branch:** `research/v29-cosserat-full-variational-audit`  
**Starting commit:** `dd6ff22d46fed692eb4fb68bbdf07f262caf7b03` (v28 tip)  
**Base integration branch inspected:** `research/integration-2026-12-25` at `dfebe4dcfea70803e2448934777a6af6f717b1f3` (untouched)  
**Overall verdict:** **CANDIDATE INCOMPLETE — FAILS C25 ACTION ACCEPTANCE GATE.** Workstreams D–G may **not** begin. No Zenodo publication was performed or authorized.

## 1. Objective and method

The audit asked whether the v28 material-tetrad/Cosserat candidate
```text
S = ∫√-g [ L_fluid(n) + (1/2) S^{ij}Ω_ij - H_spin(S,n) + L_Σ + L_grav ]
```
is a mathematically consistent, physically viable first-order Weyssenhoff/Cosserat variational action under project conventions. Historical results (including negative results and corrections ERR-04, ERR-13, ERR-14) were preserved; no prior derivation was accepted without reproduction.

Conventions: signature `(+---)`, metric-compatible Riemann–Cartan connection `Γ=Γ_LC+K`, U-05a torsion/contortion/Holst conventions, `κ16=16πG=2κ_project`, `ε^{0123}=+1`. A real spacelike triad in `(+---)` must satisfy `e_i·e_j=-δ_ij` (v28 wrote `+δ_ij`; corrected here).

Methods used:
- exact symbolic/pointwise first-jet constrained variations (`verify_material_connection.py`, 20 random frames/connections);
- exact tensor identity and component coefficient comparison (`torsion_double_counting.py`);
- independent connection variation and 24×24 Cartan–Holst operator scan (`cartan_holst_variation.py`);
- constitutive model analysis and ODE conservation tests (`spin_models.py`);
- representation-level Weyssenhoff/Dirac checks (`weyssenhoff_dirac_limits.py`);
- flat-space Belinfante/Noether algebraic validation (`noether_currents.py`);
- reduced Dirac–Bergmann constraint matrix analysis (`constraint_dof_dirac.py`);
- linearized stability/hyperbolicity tests (`stability_hyperbolicity.py`);
- independent from-scratch 24-component validation over boosts/β (`independent_validation.py`).

## 2. What was mathematically derived and tested

### C15 — Material-frame geometry (corrected)
The complete frame connection includes the spatial SO(3) connection `A_ij(v)` and the boost/acceleration block `ω_0i(u)=-a_i`; the candidate `Ω_ij=A_ij(u)=G_{ij|0}` is only the spatial-spatial block along `u`. Under the constrained parameterization `δu=v^k e_k`, `δe_j=v_j u+η^k_j e_k`, direct variation gives
```text
δΩ_ij = -D_u η_ij + [Ω,η]_ij + v^k A_{ij}(e_k) + (v_j a_i - v_i a_j)
        + e_{iμ}u^ν δΓ^μ_{νρ} e_j^ρ .
```
The provisional v28 `δΩ=D_uη+[Ω,η]` has the wrong relative sign and omits boost, spatial-connection and independent-connection terms. **Numerically:** corrected general formula vs direct variation max `3.55e-15`; corrected pure rotation `4.44e-16`; provisional v28 formula failed `20/20` trials. Classification: **corrected formula SYMBOLICALLY + NUMERICALLY VERIFIED; provisional claim FAILED.**

### C16 — Torsion coefficient / double-counting audit
Exact covariant identity:
```text
S^{ij}Ω^K_ij = Σ^{μν}u^λK_{μλν} ,       (1/2)S^{ij}Ω^K_ij = (1/2)Σ^{μν}u^λK_{μλν} .
```
Residual `3.55e-15` in rest and boosted frames. The kinetic term already supplies the U-05a Weyssenhoff source with coefficient `1/2`. With an extra `L_Σ=αΣ^{μν}u^λK_{μλν}`, the total coefficient is `β_src=α+1/2`:
- `α=0` (kinetic only): identical U-05a solution `T_U`, normalization `q_min`;
- `α=1/2` (v28 as written): source doubled, torsion solution `T_new=2T_U` for fixed `S`, eliminated spin quartic coefficient multiplied by `4`.
Non-double-counted coexistence requires `α=0` or an explicit renormalization keeping `β_src=1/2`. **Correction D: REJECTED as written.** Classification: **SYMBOLICALLY + NUMERICALLY VERIFIED.**

### C17 — Independent Cartan–Holst variation, limits, boundary
Independent variation of `(1/2)SΩ^K` with respect to the 24 torsion basis components reproduces `(1/2)b_cov·δx` with max residual `4.44e-16`. The algebraic torsion equation is
```text
(2/κ16)A(β)x + β_src b_S = 0 ,    A(β)=-M_R+(1/(2β))M_E ,    β_src=α+1/2 .
```
Limits:
- **β→∞:** `A→-M_R` invertible; finite minimal-EC torsion, `θ→1`.
- **β→0:** Holst coefficient `1/(2β)` diverges; `A` is dominated by `(1/(2β))M_E` and remains invertible for `β≠0`; for the physical source channel `T=O(β)`, effective spin term `O(β²)` (power fits `0.99999`, `1.99998`); `β=0` is singular, and the Nieh–Yan boundary coefficient diverges.
- **β→-β:** Holst sign flips; for the physical channel tested, effective coefficients/torsion norms are even. Generic sources need not be even; no universal parity claim.
- **Boundary:** U-05c gives `εR=QT-∂_cS^c`, `S^c=ε^{cabd}T_{abd}`; free boundary variation requires `δS^c|∂M=0` or counterterm `+(1/(2βκ16))∮S^c dΣ_c`. Curved-boundary/junction form remains open.
- **Invertibility scan:** 60 β values across `[-1e6,-1e-6]∪[1e-6,1e6]`, no singular β; min singular value `0.500`, condition number `1.0…4.0`; generalized eigenvalues of `M_E^{-1}M_R` have real parts `<1.6e-16` (samples `±0.5i`) — numerical evidence, not a symbolic all-β proof.

Workstream-B `Δ_{μν}=0` persists under scaling `T→2T` because `Δ` is linear in `K` (`max Δ=2.22e-16` for both α choices), so it does not diagnose double counting. **Correction E: CORRECTED/CONDITIONAL** — equation remains algebraic, but is identical to U-05a only with `α=0` (or renormalization) on a closed/fixed-boundary manifold.

### C18 — Full constrained material variation
Because v28 omits explicit fluid current/multiplier structure, a reference completion was introduced for audit:
```text
S_ref = ∫√-g { -ρ(n) + (1/2)S^{ij}Ω_ij - H_spin(S,n) + αS^{ij}Ω^K_ij
               + J^μ∂_μφ + (λ_u/2)(u²-1) + λ^i(u·e_i)
               + (1/2)λ^{ij}(e_i·e_j+δ_ij) + μ_μ(J^μ-nu^μ) + L_grav } .
```
Derived equations (full details in `VARIATIONAL_DERIVATION.md`):
- spin density: `Ω^LC_ij + (1+2α)Ω^K_ij = h_ij` on independent components, `h_a=∂H/∂x_a` reduced gradient (formal tensor derivative differs by factor 2);
- triad/matter orientation: `D_uS^{ij}+θS^{ij}=[Ω^LC,S]^{ij}+(1+2α)[Ω^K,S]^{ij}` (plus boundary term dropped/compact support); for `α=0`, `D_uS+θS=[Ω,S]`;
- `n`: `μ·u=-ρ'(n)-∂_nH_spin`;
- `J/φ/μ`: `J^μ=nu^μ`, `∂_μφ+μ_μ=0`, `∇_μJ^μ=0`;
- boost/fluid force: local rest-frame `nμ_k=(1/2)S^{ij}A_{ij}(e_k)+S^i{}_ka_i+(torsion/α terms)`;
- multipliers fixed by normal constraint projections; metric/tetrad variation given as exact variational equation; connection equation as above.
Frenkel is automatic only kinematically on the triad surface; variation-level constraints/multipliers and independent full-spin variations are not automatically solved. **Correction C: PARTIALLY CONFIRMED kinematically / CORRECTED at variation level.** C18 fails for v28 as written; reference completion is **CONDITIONALLY DERIVED**, not a fully specified v28 action.

### C19 — Constitutive closure (three models)
- Quadratic isotropic `H=aQ`, `Q=S_ijS^{ij}`: `Ω=4aS` (parallel to `S`), `[Ω,S]=0` (`1.57e-16`), only parallel transport/dilution `S^{ij}∝a^-3` in FLRW; no nontrivial precession.
- Nonlinear isotropic `H=bQ²+cQ`: `Ω=4(2bQ+c)S`, `[Ω,S]=0` (`0.0`), still trivial parallel transport.
- Anisotropic `H=aQ+d(m·s)²` with fixed material direction `m`: `[Ω,S] norm=0.895`, nontrivial precession; requires an undrived preferred material direction `m`.
None is selected by v28; **C19 FAIL** for physical closure. Classification of behavior: **SYMBOLICALLY + NUMERICALLY VERIFIED**.

### C20 — Weyssenhoff and Dirac limits
- **Weyssenhoff:** derived only under `α=0`, `H_spin=0`, algebraic torsion/closed boundary. Then `Ω^RC=0`, `D_uS^{ij}+θS^{ij}=0`; torsion-eliminated normalization matches `q_min` (ratio `1.0`); FLRW yields `S^{ij}_orth∝a^-3`, corresponding to U-06a `S_ij∝a^-1`, `S^ij∝a^-5`, `σ∝a^-3`. **CONDITIONAL.**
- **Dirac:** direct identification **FAILED**: Weyssenhoff current `Σ^{μν}u^λ` is not totally antisymmetric (projection norm ratio `1/√3=0.57735...`), while the Dirac spin current is totally antisymmetric (residual `<1e-12`) and has different rest-frame components. No controlled coarse-graining derives `H_spin(S,n)`, the material triad or `m`. **FAILED direct / OPEN coarse-graining.**

### C21 — Canonical currents and Noether identities
Flat-space canonical stress formula and connection spin source derived; Belinfante algebra `T_B=T_can+(1/2)∂_ρS^{ρμν}` verified. For a totally antisymmetric Dirac-type current, double divergence vanishes (`1.07e-16`); for Weyssenhoff-type `Σ^{μν}u^ρ` it is generically nonzero (`0.635`) and requires spin/contact equations for conservation. Particle number conservation verified in reference completion (FLRW residual `0.0`). Workstream-A corrected interacting Dirac identity is compatible on-shell flat-space (`max R=3.97e-14`), but curved Hilbert stress and curved RC diffeo/Lorentz identities remain **OPEN/CONDITIONAL**. **C21 CONDITIONAL.**

### C22 — Dirac–Bergmann constraints and DOF
Reduced spin–triad sector (fixed flat background, fixed `u`, SO(3) orientation `q^a` + `x=(S12,S13,S23)`): six primary constraints `χ_a=p_a-π_a(q,x)`, `φ_a=p_{x,a}`; PB matrix has full rank `6`, nullity `0`, all six second-class, no first-class, no secondary constraints. Phase space `12-6=6` → **3 physical canonical DOF**; orthonormality Jacobian rank `6`, nullspace dimension `3`. The material orientation is not a hidden SO(3) gauge redundancy in the reduced sector; it is three physical microstructure modes. Full fluid+gravity+connection constraint closure is **OPEN**, not inferred from field count. **C22 CONDITIONAL.**

### C23 — Stability and hyperbolicity
Reduced spin-triad sector is first order in time with no spatial spin-gradient term in fixed-`u` reduction:
- Minkowski spinless: zero-frequency modes; Hamiltonian positivity depends on `H` (`a<0` or `b<0` gives unbounded below/Hessian failures); no finite nonzero spin wave speed/hyperbolicity established.
- Homogeneous finite spin: isotropic quadratic/nonlinear -> neutral zero modes; uniaxial anisotropic positive/indefinite -> purely imaginary precession on aligned equilibrium, but Hessian indefinite/unbounded for `d<-2a`; biaxial opposite-sign anisotropy has true saddle with real growing eigenvalue `+1.54`.
- FLRW: isotropic spin perturbations decay `a^-3`; real anisotropic rate can exceed `3H` and grow.
- Fluid EOS unspecified: `c_s²<0` gradient unstable, `c_s²>1` acausal; full coupled spin–torsion–metric principal symbol **OPEN**.
**C23 FAIL** for unconditional hyperbolicity/stability; numerical audit checks themselves pass with `hyperbolicity_unconditional=false`.

### C24 — Independent numerical validation
From-scratch independent 24×24 implementation reproduces v14 operator matrices/solutions (`<1e-12`, relative solution diff `0.0`), solves five boost frames × ten β values, general spatial Frenkel spin, verifies Workstream-B `Δ` max `6.34e-16`, torsion-free residual `0.0`, arbitrary external-torsion negative control `Δ=1.1257`, linearity residual `8.17e-23`. All script/test evidence is in `validation/`; failed tests/negative controls are preserved (see `NUMERICAL_VALIDATION.md`). **C24 PASS as audit validation**, not as physical acceptance.

## 3. Mandatory correction register A–E (summary)

| Statement | Verdict | Core evidence |
| --- | --- | --- |
| A. Material orientation directly gives `D_us+[Ω,s]=0` | **REJECTED / CORRECTED** | `δΩ=-D_uη+[Ω,η]+...`; corrected transport `D_uS+θS=[Ω,S]` for `α=0`; v28 sign/θ/boundary omitted |
| B. Spin-density variation directly gives `Ω_ij=∂h/∂s^ij` | **CORRECTED / CONDITIONAL** | reduced gradient `h_a=∂H/∂x_a`; `Ω^LC+(1+2α)Ω^K=h`; `Ω_ij=h_ij` only `α=0`; tensor derivative factor 2; algebraic not transport |
| C. Frenkel fully solved by triad | **PARTIALLY CONFIRMED / CORRECTED** | kinematic `Σ^{μν}u_ν=0`; variation-level multipliers/normal forces and independent-spin Frenkel multiplier still matter; v28 metric sign wrong |
| D. RC kinetic + U-05a coexist without double counting | **REJECTED** | kinetic already 1/2 U-05a channel; `α=1/2` gives torsion ×2, quartic ×4; requires `α=0` or renormalization |
| E. Cartan equation remains algebraically identical | **CORRECTED / CONDITIONAL** | algebraic same operator, but identical only with total source 1/2 (`α=0`); otherwise `T=2T_U`; Δ=0 scaling doesn't fix coefficient |

Full evidence and new V29-CORR-01…07 entries: `CORRECTION_REGISTER.md`.

## 4. Gate matrix summary

Allowed statuses: `PASS / CONDITIONAL / FAIL / OPEN / NOT APPLICABLE`. Machine-readable table with evidence: `GATE_MATRIX.json`.

| Gate | Status | Short finding |
| --- | --- | --- |
| C15 Material-frame geometry | FAIL | provisional δΩ wrong; complete corrected formula derived (audit check PASS) |
| C16 Torsion double counting | FAIL | kinetic=1/2 source; α=1/2 doubles source, quadruples quartic spin term |
| C17 Independent Cartan–Holst variation | FAIL | derived/algebraic; identical only α=0 + closed/fixed boundary; β=0 singular |
| C18 Full constrained material variation | FAIL | requires reference fluid completion not in v28; provisional claims corrected |
| C19 Constitutive closure | FAIL | isotropic trivial; anisotropic needs undrived `m`; H_spin unspecified |
| C20 Weyssenhoff/Dirac limits | FAIL | Weyssenhoff conditional α=0,H=0; Dirac direct mismatch, coarse-graining open |
| C21 Canonical currents/Noether | CONDITIONAL | flat-space algebra/Dirac compatibility; curved RC/Weyssenhoff contact open |
| C22 Constraints/DOF | CONDITIONAL | reduced 3 DOF, 6 second-class; full coupled theory OPEN |
| C23 Stability/hyperbolicity | FAIL | no unconditional hyperbolicity; biaxial saddle/ghost/parameter failures |
| C24 Independent numerical validation | PASS | independent implementation/tests/negative controls pass; scope limited |
| C25 Action acceptance gate | FAIL | candidate incomplete; D–G may not begin |
| Legacy C1–C14 | mixed | C3/C4/C5/C6/C8/C14 conditional; C1/C7/C10/C13 fail; C9/C11/C12 open |

## 5. Final research verdict

1. **What was mathematically derived:** complete material-frame connection and corrected constrained variation; exact torsion-source identity and double-counting factors; independent Cartan–Holst variation and β/boundary behavior; reference constrained EOM (spin constitutive, transport, fluid/current, boost force, multipliers, formal metric/connection variations); constitutive classification; conditional Weyssenhoff limit; flat-space canonical/Belinfante algebra; reduced Dirac–Bergmann constraints; reduced stability spectra; representation mismatch for Dirac.
2. **What was independently tested:** 20-frame first-jet δΩ test; rest/boosted torsion identity and coefficients; independent 24×24 operator/solution over 5 boosts × 10 β; β limits/scan; three constitutive models and ODE conservation; Weyssenhoff/Dirac current projections; flat Belinfante algebra and particle continuity; PB matrix ranks; stability Jacobians/EOS/biaxial saddle; Workstream-A JSON compatibility.
3. **What failed:** v28 provisional `δΩ` formula (20/20 failure); v28 double-counted α=1/2 torsion normalization; direct Dirac identification; automatic conservation of symmetric Belinfante tensor for Weyssenhoff-type current; unconditional hyperbolicity/stability (biaxial real growth, ghost/Hessian failures, EOS failures); v28 complete action specification.
4. **Previous conclusions requiring correction:** A rejected/corrected, B conditional/corrected, C partially confirmed/corrected, D rejected, E conditional; v28 triad metric sign corrected; fluid/current/multipliers not specified; prior ERR-04/ERR-13/ERR-14 preserved and unchanged.
5. **Is the candidate now a complete variational theory?** **NO.** It remains incomplete and fails C25.
6. **Can Workstreams D–G legitimately begin?** **NO.** They depend on a complete accepted action and full constraint/Noether/stability closure; all remain blocked.
7. **Exact repository branch and commit:** branch `research/v29-cosserat-full-variational-audit`; starting commit `dd6ff22d46fed692eb4fb68bbdf07f262caf7b03`; final delivery commit recorded in Git history/reported with delivery. Integration branch `research/integration-2026-12-25` remains untouched at `dfebe4dcfea70803e2448934777a6af6f717b1f3` (inspected; no write/merge/push to integration).
8. **Did any publication occur?** **No.** No Zenodo upload/publication; no force push; only the isolated research branch is pushed if final validation succeeds.

## 6. Deliverables and reproduction

Required documents: `REPORT.md`, `ACTION_COMPLETE.md`, `VARIATIONAL_DERIVATION.md`, `TORSION_COEFFICIENT_AUDIT.md`, `CARTAN_HOLST_VARIATION.md`, `NOETHER_IDENTITIES.md`, `CONSTRAINT_AND_DOF_ANALYSIS.md`, `STABILITY_HYPERBOLICITY.md`, `NUMERICAL_VALIDATION.md`, `GATE_MATRIX.json`, `CORRECTION_REGISTER.md`; supplementary `CONSTITUTIVE_AND_LIMITS.md`, `SOURCE_AND_DEPENDENCY_MANIFEST.json`, `requirements_manifest.json`.

Run all validation and tests from repository root:
```powershell
& 'C:/Users/PlayNexus/AppData/Local/Temp/opencode/v121_cleanroom/venv/Scripts/python.exe' -B -X utf8 research/v29_cosserat_full_variational_audit/scripts/run_all_validation.py
& 'C:/Users/PlayNexus/AppData/Local/Temp/opencode/v121_cleanroom/venv/Scripts/python.exe' -B -X utf8 -m pytest -q -p no:cacheprovider research/v29_cosserat_full_variational_audit/tests
```
Evidence: `validation/RUN_ALL_VALIDATION.json`, `validation/INDEPENDENT_VALIDATION.json`, individual JSON evidence files, `validation/pytest_v29.log`.
