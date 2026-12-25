# Errata, qualification and supersession register (integration release candidate v15.0.0)

This register corrects presentation/metadata issues and qualifies published v13/v14 claims in light of Phase I–Phase III. It does not alter published archives or records.

| ID | Target | Issue | Correction / qualification |
| --- | --- | --- | --- |
| ERR-01 | v13 archive `manifest.json` / `README_RELEASE.md` | Published archive internally says `CANDIDATE - NOT PUBLISHED` / local candidate only | Published v13 record remains immutable; future archives must use neutral release wording and publication status must live outside archive. Corrected in v15 integration candidate. |
| ERR-02 | v14 archive `manifest.json` / `README_RELEASE.md` | Published archive internally says `CANDIDATE - PREPARED FOR ZENODO PUBLICATION` / local release candidate | Same correction; v14 record remains unchanged; v15 candidate uses neutral root README and manifest status. |
| ERR-03 | v14 increment archive | Archive is increment-only (53 files) and requires v13 for full source/audit stack | v15 integration candidate bundles v13 baseline payload plus v14–v23 workspaces and integration docs. |
| ERR-04 | U-05d | Free-Dirac Belinfante bridge verified; claim that quartic Holst term does not alter interacting bridge by derivative counting is only partial | Interacting Noether/Belinfante identity is NOT proven; classify U-05d free-field part PROVEN, interacting extension OPEN/needs explicit verification. |
| ERR-05 | U-06a | Contortion cancellation `Δ_{μν}=0` verified numerically for tested spins/β and one boost | Not a general symbolic proof; boosted-frame covariance of the U-05a source coupling not fully established. Classification: NUMERICALLY VERIFIED/CONDITIONALLY ESTABLISHED. |
| ERR-06 | U-08a / Workstream D | Scalar instability/no-go depends on adiabatic barotropic closure `δn/n=(3/4)δρ/ρ` and no spin/entropy/anisotropic perturbations | Conditional NO-GO for effective closure only; not a universal EC theorem; Newtonian-gauge equation validated only in radiation/matter limits, not derived from full EC action. |
| ERR-07 | Phase III planar wall | Finite torsion step imposed kinematically; Cartan source matching not enforced; signature is (-,+,+,+) | Illustrative kinematic distributional example only, not a self-consistent EC wall solution; translate signs for (+---) bulk conventions. |
| ERR-08 | U-07a / Workstream B | Linearized flat Dirac+metric principal symbol, not nonlinear constraint closure or physical DOF count | Nonlinear brackets, full first/second-class classification and nonlinear DOF count remain OPEN. |
| ERR-09 | v13/v14 records | v14 is labelled increment, version lineage includes never-published v12 candidates | Canonical reading: v13 full baseline + v14 increment + later research branches; v15 candidate is self-contained. |
| ERR-10 | GitHub repository | Default branch was v13; v14–v23 workspaces only on separate branches; 112 untracked local entries | Integration branch contains v13–v23 tracked workspaces and integration docs; preservation manifest inventories untracked local entries. Untracked files remain uncommitted and should be backed up separately. |
| ERR-11 | Conventions | Mixed (+---) bulk vs (-,+++) planar wall; multiple β/κ/torsion sign conventions | Master convention ledger records each; sign translations are mandatory before combining results. |

**Preservation rule:** published v13/v14 archives and Zenodo records are not edited. These corrections apply to the new additive integration workspace/candidate only.
