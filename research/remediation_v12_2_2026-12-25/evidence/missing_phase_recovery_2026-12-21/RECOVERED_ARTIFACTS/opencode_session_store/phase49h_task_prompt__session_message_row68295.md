<!-- RECOVERED FROM OPENCODE SESSION STORE
target: phase49h_task_prompt
phase: Phase 49H
kind: task_prompt
source: sqlite session_message rowid 68295
session_id: ses_d7e9348b4ffecAguVeDDzOovZi
message_id: msg_2938f8dab001QE7B0pOED6aYk3
timestamp_utc: 2026-12-20T13:06:28.531000+00:00
recovery_classification: R4
note: original stored content follows; nothing was reconstructed.
-->

Here is the next autonomous research prompt. It continues directly from Phase 49G and targets the unresolved general mathematical result without assuming the outcome.

\# PHASE 49H — GENERAL DIVERGENCE OPERATOR, EXACT RANK AND LOCAL REALIZABILITY\
\
\*\*Repository:\*\* \`BLACKHOLE-COSMOLOGY-LAB\`  \
\*\*Previous phase:\*\* \`research/v49g_divergence_nullspace/\`  \
\*\*Branch:\*\* Continue from the existing research branch.  \
\*\*Objective:\*\* Determine whether the residual second-derivative freedom identified in Phase 49F and partially tested in Phase 49G survives the complete PBO derivative-spin divergence under general admissible local conditions.\
\
\## CENTRAL RESEARCH QUESTION\
\
Phase 49F identified a formal 30-dimensional residual second-derivative space.\
\
Phase 49G established a restricted result:\
\
\- Residual dimension: 30.\
\- Restricted divergence rank: 3.\
\- Restricted divergence kernel: 27.\
\- At least one contributing residual direction has an explicit smooth Frenkel-compatible realization.\
\
Determine the corresponding result without assuming flat spacetime, constant velocity or vanishing velocity gradients.\
\
\*\*Does the residual second-derivative freedom generically survive the complete divergence operator, and what additional geometric or compatibility conditions change its rank?\*\*\
\
Do not assume the answer.\
\
\---\
\
\## 1. REPOSITORY PRESERVATION AND SOURCE AUDIT\
\
Inspect:\
\
\- Phase 49C.\
\- Phase 49D.\
\- Phase 49E.\
\- Phase 49F.\
\- Phase 49G.\
\- All associated scripts, matrices, reports and test outputs.\
\
Specifically:\
\
1\. Locate the actual Phase 49F constraint-matrix construction.\
2\. Determine whether its constraints were independently derived from the twice-differentiated Frenkel identity.\
3\. Re-run all existing executable checks.\
4\. Recover the exact 30 × 60 matrix.\
5\. Reconstruct its rational null-space basis.\
6\. Independently verify rank 30 and nullity 30.\
7\. Compare the Phase 49G hand derivation against the actual Phase 49F matrix.\
8\. Identify any inconsistency in index ordering, tensor symmetries or component conventions.\
\
Preserve all original reports and scripts.\
\
Do not overwrite previous phase results.\
\
Do not delete or reorganize unrelated files.\
\
Phase 49G remains PARTIAL.\
\
\## 2. DERIVE THE COMPLETE GENERAL DIVERGENCE\
\
Start from:\
\
\\[\
D\_{\mu\nu}\
\=\
-2c h^{\alpha\beta}\
\nabla\_\alpha\
\left(u\_{(\mu}S\_{\nu)\beta}\right),\
\\]\
\
where\
\
\\[\
h^{\alpha\beta}\
\=\
g^{\alpha\beta}-u^\alpha u^\beta.\
\\]\
\
Derive:\
\
\\[\
\nabla^\mu D\_{\mu\nu}\
\=\
-2c\nabla^\mu\
\left[\
h^{\alpha\beta}\
\nabla\_\alpha\
\left(u\_{(\mu}S\_{\nu)\beta}\right)\
\right].\
\\]\
\
Expand every product-rule contribution.\
\
Separate:\
\
1\. Derivatives of the spatial projector.\
2\. First derivatives of velocity.\
3\. First derivatives of spin.\
4\. Second derivatives of velocity.\
5\. Second derivatives of spin.\
6\. Curvature contributions.\
7\. Terms involving mixed velocity-spin derivatives.\
\
Define all intermediate tensors explicitly.\
\
Maintain correct covariant and contravariant index positions.\
\
Use a clearly documented Riemann tensor convention.\
\
Do not assume:\
\
\- Homogeneity.\
\- Isotropy.\
\- Geodesic motion.\
\- Constant velocity.\
\- Constant spin.\
\- A particular spin-transport equation.\
\
Additional assumptions must be introduced individually and labelled.\
\
\## 3. EXTRACT THE GENERAL SECOND-SPIN-DERIVATIVE OPERATOR\
\
Define:\
\
\\[\
H\_{\mu\alpha\rho\sigma}\
\=\
\nabla\_\mu\nabla\_\alpha S\_{\rho\sigma}.\
\\]\
\
Extract every occurrence of H from:\
\
\\[\
\nabla^\mu D\_{\mu\nu}.\
\\]\
\
Write the result as:\
\
\\[\
\left(\nabla^\mu D\_{\mu\nu}\right)\_{H}\
\=\
\mathcal L\_\nu(H).\
\\]\
\
Provide the complete coefficient tensor.\
\
Explicitly identify:\
\
\- Every contraction involving the divergence index.\
\- Every contraction involving the derivative indices.\
\- Every contraction involving the antisymmetric spin indices.\
\- The effect of the spatial projector.\
\- The relationship between symmetric and antisymmetric derivative-pair components.\
\
Do not incorrectly assume:\
\
\\[\
H\_{\mu\alpha\rho\sigma}\
\=\
H\_{\alpha\mu\rho\sigma}.\
\\]\
\
Use the curvature commutator to determine the antisymmetric derivative-pair contribution.\
\
Separate curvature-determined contributions from independently variable symmetric second derivatives.\
\
\## 4. GENERAL RESIDUAL NULL-SPACE ANALYSIS\
\
Construct the exact divergence map restricted to the Phase 49F formal residual null space.\
\
Use rational or exact symbolic arithmetic.\
\
Required calculations:\
\
1\. Explicit rational basis of the 30-dimensional residual space.\
2\. General divergence coefficient matrix.\
3\. Exact matrix dimensions.\
4\. Exact generic rank.\
5\. Exact generic nullity.\
6\. Explicit kernel basis.\
7\. Explicit residual basis directions producing nonzero divergence.\
\
Calculate:\
\
\\[\
\operatorname{rank}\
\left(\
\mathcal L\big|\_{\ker C}\
\right).\
\\]\
\
Do not confuse the rank of the original constraint matrix with the rank of the restricted divergence operator.\
\
\### Generic versus special configurations\
\
Determine the rank under generic admissible lower-order data.\
\
Then separately examine:\
\
\- Constant velocity.\
\- Geodesic velocity.\
\- Nonzero acceleration.\
\- Nonzero expansion.\
\- Nonzero shear.\
\- Nonzero vorticity.\
\- Curved spacetime.\
\- Vanishing curvature.\
\- Different admissible spin configurations.\
\
Identify which conditions genuinely change the rank.\
\
If rank depends on background variables, derive the relevant minors or determinant conditions identifying exceptional rank strata.\
\
Do not substitute numerical examples for a generic exact-rank calculation.\
\
\## 5. INDEPENDENT LOCAL REALIZABILITY\
\
The formal null space does not automatically represent realizable smooth spin fields.\
\
Investigate local smooth fields satisfying:\
\
\\[\
S\_{\rho\sigma}=-S\_{\sigma\rho},\
\\]\
\
\\[\
u^\rho S\_{\rho\sigma}=0,\
\\]\
\
\\[\
u^\mu u\_\mu=1.\
\\]\
\
Construct explicit local coordinate or tetrad examples.\
\
Determine whether the residual directions affecting divergence can be independently realized.\
\
Account for:\
\
\- Differentiated Frenkel constraints.\
\- Second differentiated Frenkel constraints.\
\- Curvature commutators.\
\- Derivatives of the velocity field.\
\- Compatibility conditions between prescribed jets.\
\
Distinguish:\
\
A. Formal algebraic admissibility.\
\
B. Local smooth-field realizability.\
\
C. Dynamical admissibility under an actual spin-transport equation.\
\
Do not claim C from A or B.\
\
If complete realizability cannot be established, identify the exact mathematical obstruction and state what additional theorem or data are needed.\
\
\## 6. INDEPENDENT IMPLEMENTATION\
\
Create an implementation independent of the Phase 49F and 49G calculations.\
\
Use exact arithmetic wherever possible.\
\
The independent implementation must:\
\
\- Reconstruct the constraint matrix.\
\- Independently calculate its null space.\
\- Construct the general divergence operator.\
\- Calculate the restricted rank.\
\- Verify the kernel.\
\- Verify every claimed nonzero residual direction.\
\- Check all tensor symmetries.\
\- Verify the curvature commutator convention.\
\- Test explicit local smooth-field examples.\
\
Avoid circular verification.\
\
At least one independent verification should use a different construction strategy from the primary implementation.\
\
Record:\
\
\- Python version.\
\- SymPy version.\
\- Dependencies.\
\- Execution commands.\
\- Exact outputs.\
\- Test results.\
\
\## 7. REQUIRED DELIVERABLES\
\
Create:\
\
\`research/v49h_general_divergence_operator/\`\
\
Required files:\
\
1\. \`phase49h_report.md\`\
2\. \`general_divergence.py\`\
3\. \`divergence_expansion.md\`\
4\. \`divergence_coefficient_tensor.json\`\
5\. \`constraint_matrix_reconstruction.py\`\
6\. \`residual_nullspace_basis.json\`\
7\. \`general_rank_analysis.py\`\
8\. \`rank_stratification.json\`\
9\. \`kernel_basis.json\`\
10\. \`local_realizability.py\`\
11\. \`local_realizability_results.md\`\
12\. \`independent_verification.py\`\
13\. \`test_log.txt\`\
14\. \`assumptions_and_conventions.md\`\
15\. \`unresolved_questions.md\`\
\
Do not fabricate outputs.\
\
If a calculation cannot be completed, create a clearly labelled partial deliverable explaining:\
\
\- What was attempted.\
\- What was established.\
\- What remains uncomputed.\
\- Why the calculation stopped.\
\
Never place guessed symbolic results into machine-readable files.\
\
\## 8. SCIENTIFIC CLASSIFICATION\
\
Use:\
\
\- A — Established.\
\- B — Established under explicit assumptions.\
\- C — Underdetermined.\
\- D — Contradicted by a verified counterexample.\
\
Classify these independently:\
\
1\. Phase 49F constraint-matrix reproducibility.\
2\. General divergence expansion.\
3\. General H coefficient tensor.\
4\. General residual divergence rank.\
5\. Generic divergence kernel.\
6\. Special-background rank changes.\
7\. Local smooth-field realizability.\
8\. Dynamical admissibility.\
9\. Complete PBO tensor conservation.\
\
Keep mathematical classification separate from execution status.\
\
A successful script does not automatically establish the mathematical validity of its encoded assumptions.\
\
Do not award A to a result that depends on unverified constraints.\
\
Do not claim complete PBO conservation without establishing the complete tensor conservation equation.\
\
\## 9. RESEARCH INTERPRETATION\
\
Explicitly assess the significance of Phase 49G.\
\
Determine whether its restricted result:\
\
\- Is reproduced by the independently reconstructed matrix.\
\- Is consistent with the general operator.\
\- Survives as a special case of the general result.\
\- Requires correction because of an indexing or compatibility issue.\
\
Do not discard a valid restricted result merely because the general case is harder.\
\
Do not promote a restricted result into a general theorem.\
\
If the general calculation establishes that some residual directions necessarily survive, state the precise theorem and assumptions.\
\
If the divergence eliminates the entire realizable residual space under certain conditions, identify those conditions exactly.\
\
If the result is underdetermined, explain why.\
\
\## 10. GIT AND REPOSITORY SAFETY\
\
Work additively.\
\
\- Preserve all existing commits.\
\- Do not amend or rewrite history.\
\- Preserve original phase reports.\
\- Preserve all unrelated untracked files.\
\- Do not stage Zenodo archives or release scripts.\
\- Run tests before staging.\
\- Review staged paths.\
\- Review the final diff.\
\- Do not push.\
\- Do not publish.\
\- Do not upload to Zenodo.\
\- Do not modify existing Zenodo releases.\
\- Do not perform destructive cleanup.\
\
A partial phase may be committed locally if its actual results and limitations are accurately documented.\
\
If committed, report the exact commit hash.\
\
Otherwise leave the work uncommitted and report why.\
\
\## 11. FINAL REPORT\
\
Report:\
\
1\. Exact general divergence expression.\
2\. Complete H coefficient tensor.\
3\. Reconstructed Phase 49F residual dimension.\
4\. Exact generic restricted divergence rank.\
5\. Generic kernel dimension.\
6\. Explicit nonzero residual directions.\
7\. Special-background rank conditions.\
8\. Local smooth-field realizability.\
9\. Dynamical admissibility.\
10\. Independent verification results.\
11\. Exact files created.\
12\. Git status and commit hash, if applicable.\
13\. Remaining mathematical obstacles.\
\
\## FINAL SCIENTIFIC STANDARD\
\
The central question is:\
\
\*\*Does the formal 30-dimensional second-derivative freedom survive as genuinely realizable, divergence-relevant freedom in the general PBO tensor, or do the complete geometric and compatibility identities eliminate it?\*\*\
\
Calculate rather than speculate.\
\
A result of A, B, C or D is acceptable when justified.\
\
A mathematically rigorous negative result is as valuable as a positive one.\
\
Do not force the original cosmological hypothesis to succeed.\
\
The objective is an independently verifiable mathematical contribution, not confirmation of a preferred physical interpretation.\
\
No push, publication, Zenodo upload or release modification.\

**My instruction:** Do not let the agent report a generic rank based on random numerical substitutions. The decisive result must come from exact symbolic or rational analysis, with the local realizability question treated separately.

Reload response 