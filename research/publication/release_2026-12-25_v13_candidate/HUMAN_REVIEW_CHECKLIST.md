# Human review checklist - v13.0.0 candidate (NOT published)

- [ ] Confirm no upload/publication is authorized yet; v13 candidate remains local.
- [ ] Verify archive SHA-256 `a3d221dc17565d0b57427cc00da8350d5168e479dd2040824f18184f97ee1de8` and size 15,537,940 bytes against `manifest.json` and `extraction_verification.json`.
- [ ] Review `COMPLETE_PHASE_REGISTER.md/.json`: 104 rows, every disposition, non-phase notes (2A, 14A, 51A-51J).
- [ ] Review `DEFECT_AND_REPAIR_REGISTER.md/.json`: 24 defects (20 repaired, 3 confirmed limitations, 1 policy-resolved, 0 remaining actionable), especially D-008 (Phase 49A correction) and D-024 (database mutation incident restored from preservation archive).
- [ ] Review `MATHEMATICAL_VERIFICATION_REGISTER.md/.json` and `SCIENTIFIC_CLAIMS_AND_LIMITATIONS.md`: confirm established vs conditional vs open theoretical items.
- [ ] Review `CROSS_PHASE_DEPENDENCY_AUDIT.md/.json` and `PHASE_RECONSTRUCTION_LOG.md/.json`.
- [ ] Review `SOURCE_VERIFICATION_REGISTER.md/.json`; spot-check Hehl et al. (1976) p.409 quote, PBO Eq. (4.6)/(4.7)/(4.43) inconsistency, Popławski 2012 Dirac Eqs. (11)-(26), Phase 49A export evidence.
- [ ] Review `clean_room_validation_report.md` and `clean_room_validation.json`; reproduce in fresh venvs from `requirements_manifest.json` (research profile) and `requirements.txt` (application profile).
- [ ] Confirm database (`6e979cc0…`) and generated experiment data remain excluded; confirm root tests are run only in isolated copies.
- [ ] Confirm awareness of open items U-05..U-08 (complete EC action, full torsionful transport, physical DOF/hyperbolicity, inhomogeneous/black-hole-interior physics) — NOT_RESOLVED, not engineering defects.
- [ ] Confirm spin micro-average convention decision (baseline alpha=kappa(ℏc)^2/32 vs M2/M3/M4/Dirac) and that 1/8 is presented as an assumed convention.
- [ ] Confirm metadata, release notes and non-claims before any Zenodo action.
- [ ] If publication approved: create new version from concept DOI `10.5281/zenodo.25312341`, `isNewVersionOf` v11 DOI `10.5281/zenodo.25608046`; upload archive + manifest.json + metadata.json; verify checksums; publish; preserve v11 and earlier records.
