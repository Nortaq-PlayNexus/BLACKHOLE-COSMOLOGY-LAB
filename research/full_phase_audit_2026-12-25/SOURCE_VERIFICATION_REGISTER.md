# Source verification register - v13

| ID | Source | Evidence | SHA-256 | Verified | Use |
| --- | --- | --- | --- | --- | --- |
| S-OK1987 | Obukhov & Korotky, Class. Quantum Grav. 4 (1987) 1633-1657 | PDF + OCR (local verified copy) | `f3b41b5cea093e1d318d56afe288acc110ada1ebda57daff5565d81fed2c840d` | True | Eqs. (3.23)-(3.25), (3.30)-(3.31); dotted-index meaning remains C |
| S-PBO2017 | Ponomarev, Barvinsky & Obukhov, Gauge Approach and Quantization Methods in Gravity Theory (Nauka, 2017, ISBN 978-5-02-040047-4) | Downloaded book PDF | `d74dda36198efac3d454aba66e70bce165c60203f59f2970199d2c960ee53677` | True | Eqs. (4.6)-(4.7) p.61; p.75 Eq. (4.43) printed S^2=hbar^2 rho^2/8 identified as factor-2/4 source inconsistency (v12.2 U-02) |
| S-BHL2007 | Brechet, Hobson & Lasenby, CQG 24 (2007) 6329, arXiv:0706.2367v1 | arXiv HTML | `bb50bb6d0a3105f6afc2f102b361baf6e591e68a9b719479e4a06d85a997501d` | True | Eqs. (1), (13), (18)-(22), (27), (29) |
| S-POP2012 | Popławski, Phys. Rev. D 85, 107502 (2012), arXiv:1111.4595v2 | arXiv HTML | `299ce7513ae388001da50e606d1311161658769f5ea5c98aec76c1d938c79d85` | True | Dirac branch Eqs. (11)-(26), normalization 1/8, cusp bounce Eq. (24) |
| S-POP2016 | Popławski, ApJ 832, 96 (2016), arXiv:1410.3881v2 | arXiv HTML | `a82fa0e7ace58147fd4b3a558143041f20ab2d9fbada0419d2a4702a47fce27c` | True | Eqs. (4)-(11), alpha=kappa(hbar c)^2/32 |
| S-CUBERO2020 | Cubero & Popławski, CQG 37, 025011 (2020), arXiv:1906.11824v1 | arXiv HTML | `76b48e4a29f56d204276a85826c4a23082027d174080683f15ef80e6b0344f7f` | True | Spin-fluid alpha baseline; not Dirac branch |
| S-HEHL1976 | Hehl, von der Heyde, Kerlick & Nester, Rev. Mod. Phys. 48, 393 (1976) | Downloaded review PDF | `a5aa872c97e88f2a5e72554974166e3c51c5b078889bcf8e531afda4b958bcb9` | True | p.409 statement random-spin squared-density scaling is assumed; resolves micro-average as assumption |
| S-EXPORT-MAIN | OpenCode main session export, session ses_d7e9348b4ffecAguVeDDzOovZi (1734 messages) | <BACKUP_ARCHIVE>/blackhole_cosmology_lab_v1.json | `528e134f96966f50a47fdda508e998e2ec6206bfce07e8c0ee73a1cb6d1be0b8` | True | Phase 49A message 1493->1494 conflict resolution (D-008); Phase 29 etc. provenance |
| S-EXPORT-49 | OpenCode Phase 49N-49X provenance export | <BACKUP_ARCHIVE>/phase_49N_49X_provenance_audit.json | `562491c4b5247d9e8ba85deecada4b6e2bd4d95fe995799a273b581d9cb6a96e` | True | Phase 49N-49X provenance corroboration |
| S-V10ARCHIVE | v10.0.0 phases 15-28 archive, record 25448271 | research/zenodo_v10_release_candidate/BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip | `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c` | True | Phases 15-28 source material; 4 post-manifest sanitized members recorded |

## Source conflict resolutions

- **Phase 49A: recovery assessment said no 49A task/response; reconciliation register said prompt 1493/report 1494 attempted/refused; v12.2 followed recovery assessment and called NOT_A_PHASE.**  
  Resolution: Primary export inspected directly: message 1493->1494 exists; assistant states cannot honestly complete Phase 49 and created no files. Correct disposition NOT_COMPLETED (R5 attempted/refused). D-008/C-037.  
  Evidence: reconstructed/phase49a_primary_evidence.md; MATH-11
- **PBO Eq. (4.43) printed S^2=hbar^2 rho^2/8 vs Poplawski-converted S_OK^2=(hbar n)^2/32 and PBO Eq. (4.6) spin-1/2 value (hbar n)^2/16.**  
  Resolution: Source-level inconsistency/unstated convention; PBO printed value 2x its own Eq. (4.6) spin-1/2 value and 4x Poplawski-converted; retained only as conditional model M3. D-019.  
  Evidence: 
- **v12.0 GAP-7 S^2=s^2=sigma^2/8=(hbar c n_f)^2/8 vs tensor conversion s_P=2S_OK.**  
  Resolution: Mixed scalar conventions corrected in C-025; S_proj^2=(hbar c n)^2/32 when s_P^2=(hbar c n)^2/8; q equality verified MATH-01.  
  Evidence: 
- **v12.1 said Dirac branch requires Cubero-Poplawski temperature law; Cubero-Poplawski 2020 treats spin-fluid branch.**  
  Resolution: Poplawski 2012 Eqs. (11)-(26) supply Dirac temperature closure; Cubero-Poplawski 2020 spin-fluid baseline; corrected in v12.2 C-035/MATH-07.  
  Evidence: 
