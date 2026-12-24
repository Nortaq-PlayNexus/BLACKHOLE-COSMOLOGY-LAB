# Disposition of the seven missing phase entries (v12.2)

**Former status (v12.1 audit):** seven entries had no phase directory and no primary record, marked `UNRESOLVED`: **29, 49A, 49B, 49H, 49K, 49L, 49M**.

**v12.2 disposition (U-04): RESOLVED provenance/disposition.** A read-only recovery investigation (2026-12-21) searched the full local filesystem, 1,026 archives, git history/reflog/unreachable blobs, and the OpenCode session database + WAL (15.4 GB raw scan) and found **no original report file or deliverable set for any of the seven phases**. Five missing 49 sub-phases and Phase 29 have recovered session messages; Phase 49A has no genuine record. The recovery evidence is curated (clean of local paths, unmodified) into `evidence/missing_phase_recovery_2026-12-21/` with `CURATION_MANIFEST.json` (18 files, SHA-256 verified). No original phase report is claimed to exist, and none was fabricated.

Evidence: `scripts/missing_phase_disposition.py` → `validation/missing_phase_disposition_results.json`; curated assessment documents and recovered artifacts under `evidence/missing_phase_recovery_2026-12-21/`.

## 1. Dispositions

| Phase | Disposition | What the evidence shows | Later status / successor |
| --- | --- | --- | --- |
| **29** | `STATUS_RECOVERED_NO_REPORT_R3` | Complete stored status recovered (`ses_d7e9348b…`, session_part row 108766): material-tetrad equation `D_u σ + σΩ^T + Ωσ = 0`; rotation and acceleration terms appeared to cancel, implying `D_u S = 0` for all flows, which conflicts with OK 1987 Section 4; status records conflict as UNRESOLVED. No phase 29 report file exists; recovered only as a status message (R3). | v12.1 reassessment (C-021) confirmed the acceleration-cancellation claim is false for the unprojected derivative; transport scope corrected in C-029. No `research/v29` created. Scientific content tracked as superseded; missing-record gap closed. |
| **49A** | `NOT_A_PHASE_R5` | No task prompt, response, file, git path, archive entry or genuine reference exists. The only text matching "Phase 49A" is ordinary prose ("Phase 49 **a** serious investigation"). Planning messages name 49B as the next step. | No report ever existed; entry closed as not-a-phase (R5). |
| **49B** | `ATTEMPTED_NOT_COMPLETED_R3` | Stored agent response (row 108953) recovered: establishes the torsion-free curvature commutator as A under the stated convention; explicitly states "I did not create the Phase 49B files or symbolic tests"; leaves component counts, divergence contractions and complete PBO conservation at C. | Superseded by 49Q–49U (curvature identities) and Phase 73 torsion term `−T^λ_{μα}Q_{λνβ}`; no files were ever produced. |
| **49H** | `ATTEMPTED_NOT_COMPLETED_R3` | Stored response (row 109051): "I cannot complete Phase 49H in this response"; lists general divergence, H coefficient, residual rank, kernel, local realizability and PBO conservation as C; "No Phase 49H deliverable files were created." Later 49I prompt records 49H attempted but not completed. | Superseded by 49I/49J hand derivations and 49N exact 30×60 matrix (rank 30/nullity 30; restricted 42×60 rank 42/nullity 18). |
| **49K** | `ATTEMPTED_NOT_COMPLETED_R3` | Stored response (row 109073): "I cannot complete Phase 49K in this response, and I will not fabricate its machine-verified outputs"; no files created. | Superseded by 49N exact matrix and v12.1 H-sector scope correction (selection/projection, not physical DOF). |
| **49L** | `ATTEMPTED_NOT_COMPLETED_R3` | Stored response (row 109075): "Not completed as specified. No standalone exact-arithmetic tensor program was written or executed in this response, and no files were created." Contains hand derivation of the 30-row H-sector argument (`u^ν H_{μα νβ} = H_{μα 0β}`, β=0 identity, β=j fixes `H_{(μα)0j}` for 10 symmetric pairs × 3 spatial j → rank 30/nullity 30). | Hand result confirmed by 49N exact integer matrix; no files ever created. |
| **49M** | `ATTEMPTED_NOT_COMPLETED_R3` | Stored response (row 109077): "Not completed. No exact-arithmetic tensor program was written or executed in this response, and no Phase 49M deliverable files were created." Same hand-derived 30-row H-sector argument as 49L, with explicit C for machine verification and exported null-space basis. | Confirmed by 49N; no files ever created. |

## 2. Curated evidence included

`evidence/missing_phase_recovery_2026-12-21/` (18 files, unmodified, local-path-free subset; verified by `CURATION_MANIFEST.json`):

- `PHASE_29_RECOVERY_ASSESSMENT.md`, `PHASE_49_MISSING_SUBPHASES_ASSESSMENT.md`, `BACKUP_EXPORT_VERIFICATION.md`
- `search_evidence/phase49_subphase_investigation.json`
- `RECOVERED_ARTIFACTS/opencode_session_store/`: Phase 29 status and dependent output; 49B response + task context; 49H task + response; 49I prompt noting 49H incomplete; 49K task + response; 49L task + response; 49M task + response; 49N prompt after 49M
- `README.md` (curation note) and `CURATION_MANIFEST.json`

Not redistributed: search logs and files containing local absolute paths (excluded from the public payload by hygiene policy; the assessment reports summarise their scope and findings). Full original recovery workspace remains in the repository (`research/recovery/missing_phase_recovery_2026-12-21/`, untracked) and is not modified.

## 3. Limitations preserved

- "No local record found" does not prove absence on remote/cloud systems; those were not searched. Within all searched local sources no report exists.
- R3 = complete stored message recovered, not a complete phase report; the status/responses are evidence of what was attempted, not a substitute phase report.
- The 85-entry audit status counts are unchanged (PASS 12, PARTIAL 28, C 32, FAIL 6, UNRESOLVED 7); v12.2 adds the disposition fields above so that no entry remains an unexplained "missing record". The scientific claims of the attempted/unfinished phases remain superseded/C as recorded.
