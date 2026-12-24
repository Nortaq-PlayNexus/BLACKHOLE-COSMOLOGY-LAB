# Historical v10 archive: Phases 15-28

This directory preserves, byte-for-byte, the payload archive of published Zenodo version **10.0.0** for provenance of phases 15-28, which were not part of the v11.0.0 or v12.0.0 payloads.

| Field | Value |
| --- | --- |
| File | `BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip` |
| Bytes | 773,910 |
| SHA-256 | `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c` |
| Payload files | 39 (`research/v15/` ... `research/v28/`, including reports, JSON artifacts, tests and verification scripts) |
| Zenodo record | `25448271` |
| DOI | `10.5281/zenodo.25448271` |
| Concept DOI | `10.5281/zenodo.25312341` |
| Version | `10.0.0` |
| Publication date | 2026-12-20 |
| Local source | `research/zenodo_v10_release_candidate/` (release receipt and manifest) |

The `manifest.json` in this directory is the v10 release-candidate manifest (39 payload entries with bytes and SHA-256). The v12.1 regression test `test_v10_archive_history_present_and_intact` verifies that the archive's SHA-256, byte size and member list match the published archive, that 35 of 39 members match the release-candidate manifest byte-for-byte, and that the remaining 4 members are exactly the post-manifest local-path sanitization edits (`<HOME>` substitution, 12 bytes shorter each): `research/v16/CONTINUOUS_RESEARCH_STATE.md` (SHA-256 `ca90d17e…`, 5,825 bytes), `research/v25/phase25_report.md` (`4a400258…`, 2,628 bytes), `research/v26/obukhov_korotky_local_pdf_audit.md` (`681ade97…`, 753 bytes), `research/v28/phase28_report.md` (`066ce81b…`, 1,288 bytes). The published archive (SHA-256 above) is authoritative and is not altered; the release-candidate manifest discrepancy is recorded here. The file is redistributed unmodified for historical phase-15-28 source access; it is not a v12.1 scientific result.

Citation: N. Clark, *BLACKHOLE COSMOLOGY LAB research record: variational spin closure, constraints and principal-symbol audits (Phases 15-28)*, version 10.0.0, Zenodo (2026), DOI `10.5281/zenodo.25448271`. Previous versions remain the archival record.
