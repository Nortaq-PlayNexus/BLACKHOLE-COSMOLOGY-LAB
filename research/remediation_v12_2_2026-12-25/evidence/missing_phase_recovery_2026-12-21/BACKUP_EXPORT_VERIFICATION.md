# Backup export verification (D:\OPENCODE_BACKUPS)

**Date:** 2026-12-21  
**Files supplied by the researcher:**

```text
D:\OPENCODE_BACKUPS\BLACKHOLE-COSMOLOGY-LAB\blackhole_cosmology_lab_v1.json
D:\OPENCODE_BACKUPS\BLACKHOLE-COSMOLOGY-LAB\phase_49N_49X_provenance_audit.json
```

## Identity

| File | Bytes | Last modified (UTC) | SHA-256 |
|---|---:|---|---|
| `blackhole_cosmology_lab_v1.json` | 24,813,844 | 2026-12-21 (mtime 1797829062) | `528e134f96966f50a47fdda508e998e2ec6206bfce07e8c0ee73a1cb6d1be0b8` |
| `phase_49N_49X_provenance_audit.json` | 2,655,372 | 2026-12-21 (mtime 1797829064) | `562491c4b5247d9e8ba85deecada4b6e2bd4d95fe995799a273b581d9cb6a96e` |

Both are UTF-8 with a BOM. Each is a JSON object with `info` and `messages`:
1,734 messages for `ses_d7e9348b4ffecAguVeDDzOovZi` ("Blackhole cosmology lab
v1.0") and 268 for `ses_d6c5625e6ffeOS62o4C9dHaC0l` ("Phase 49N-49X provenance
audit"). They are session exports, not phase deliverables.

## Search and comparison

Every string in both exports was searched with the strict phase patterns. There
were **22 unique matching strings, all in the main session export**; none in the
provenance export.

| Result | Count | Detail |
|---|---:|---|
| Exact duplicate of an already recovered artifact | 4 | 49B, 49K, 49L, 49M agent responses (byte-equal after whitespace normalization) |
| Same content, encoding-degraded (mojibake) | 2 | Phase 29 status text and 49H agent response; the DB copies are cleaner UTF-8 |
| Already-present phase material, not missing-phase content | 2 | A Phase 30 report and a shell command that writes the existing v30 files |
| Task prompts / planning context | 14 | Prompts for 49B/H/K/L/M and Phase 29/30/31; no new derivations |
| Phase 49A content | 0 | No genuine 49A record |

No matching string contains a complete Phase 29 report or a completed
49B/H/K/L/M report. The exports therefore **corroborate the existing R3
classifications and add no new recovered phase content**.

## Deeper re-search (underscore-aware)

After the first comparison, the exports were searched again with patterns that
allow underscore-separated names (`v29_...`, `v49_h_...`), which a word-boundary
pattern misses. The whole 25 MB of message text was walked and every
`research/vN...` path and every tool write target was collected.

| Finding | Count |
|---|---:|
| Unique research paths mentioned anywhere | 167 |
| Write targets collected | 719 |
| **Writes to a missing-phase path** (`v29`, `v49a/b/h/k/l/m`) | **0** |
| Attachment records (`files`) | 0 |

The missing-phase paths appear only as *requested* locations in task prompts:

```text
research/v29
research/v49b
research/v49h_general_divergence_operator
research/v49k_machine_verified_divergence
research/v49l_exact_frenkel_reconstruction
research/v49m_independent_frenkel_reconstruction
```

No `v49a` path is mentioned at all. The tool calls around the Phase 29 and 49
turns are unrelated work (other research projects) or writes of the existing
v30/v49J files. The reasoning parts of these messages are stored encrypted
with empty text, so model-internal intermediate reasoning is not recoverable.

The scientific continuity is in later existing phases: 49B's curvature
commutator fed 49C/49Q/49U, 49H's divergence attempt fed 49I/49J, and the 49L/
49M hand 30-row argument was machine-verified in 49N. Nothing indicates a
completed report that was lost.

## Classification

The two exports are recorded as **corroborating duplicate sources (R3
corroboration)**, not as R1/R2 recoveries. Their full message content was not
copied into `RECOVERED_ARTIFACTS` because it duplicates the session store and
contains unrelated conversation; the matched strings were compared in place
and their hashes are recorded in this workspace.
