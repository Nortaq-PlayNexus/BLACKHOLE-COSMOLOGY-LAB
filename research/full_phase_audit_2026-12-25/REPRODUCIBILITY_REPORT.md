# Reproducibility report - v13

Baseline: branch `research/v13-full-phase-audit-2026-12-25` head `ed84a5caa1a43b48f40294c1839ffb0801cba261`, 1631 files, 113913479 bytes (INVENTORY_BEFORE.json).

## Archive checksums

| Archive | Bytes | SHA-256 | Expected match |
| --- | --- | --- | --- |
| v10_v15_v28 | 773910 | `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c` | True |
| v11_v30_v75 | 1516464 | `a3a025820bdbe52183951290bf62d227c1e761b1f056e40b412ac3292c767c4f` | True |
| v12_0_candidate | 1599365 | `2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb` | True |
| v12_1_candidate | 2333776 | `9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc` | True |
| v12_2_candidate | 2455252 | `d051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0` | True |
| zenodo_full_v2_v10 | 7425127 | `69665d616c064c3c517034b0aeb667bee6b52591bbd0787bf4036e7f417ac003` | None |

## Findings

- v4 run_experiments numeric outputs identical; only v4_background_comparison.png hash and manifest entry differ because matplotlib version (3.10.1 vs 3.11.2) changes PNG bytes.
- v5 experiment_results numeric arrays identical; only PNG SHA entries in experiment_results/sha manifest differ for same reason.
- v6 software_environment.json package pins differ under current global env; normalized env field considered volatile; equation_inventory/experiment results unchanged.
- v7 historical runner overwrote artifacts with FAIL in sandbox because local temp baseline missing; reconstructed validator uses repo-local archived baseline and writes nothing; 10/10 manifest + 14/14 zenodo hashes PASS.
- v12.1 tests are archive-layout tests (fail in repo tree because archive history absent/db present); extracted archive clean-room passes 11/11.
- Root app requirements and research dependency pins differ; two declared clean-room profiles used (app requirements.txt; research v12.2 manifest).

Local path dependencies: {'historical_python_files': 15, 'historical_phase_files_in_public_payload': 33, 'clean_v13_harness_local_paths': 0, 'policy': 'historical originals preserved byte-identically (including documented local-path text as archival content); v13 workspace/harness path-free and v13 workspace payload files sanitized; documented in D-010'}
