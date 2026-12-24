# Primary-source evidence and file hashes (v12.1)

The v12.1 normalization audit inspected the following primary sources. Full third-party PDFs/HTML are **not redistributed** in the release; only short equation transcriptions, page references and file hashes are recorded here for provenance. Hashes were computed on the exact files inspected during the 2026-12-25 v12.1 pass.

## 1. Source files inspected

| Source | Version / identifier | Format | Bytes | SHA-256 | How inspected |
| --- | --- | --- | --- | --- | --- |
| Obukhov & Korotky 1987, *Class. Quantum Grav.* 4, 1633 | local PDF copy | PDF | 1,441,241 | `f3b41b5cea093e1d318d56afe288acc110ada1ebda57daff5565d81fed2c840d` | PDF + OCR text; Eq. (3.23), (3.24), (3.25), (3.31) |
| Obukhov & Korotky 1987 OCR text | OCR of the above | TXT | 79,846 | `eb05a99b7d188de6e763ef42e5e93f04972e240d6a366c61518ab2ab2bcc6141` | text search/read; OCR errors flagged |
| Ponomarev, Barvinsky & Obukhov 2017, *Gauge Approach and Quantization Methods in Gravity Theory* (Nauka, ISBN 978-5-02-040047-4) | downloaded PDF (2017) | PDF | 9,344,792 | `d74dda36198efac3d454aba66e70bce165c60203f59f2970199d2c960ee53677` | page text extraction + visual crop of Eq. (4.7); pp. 58–61, 74–75 |
| BHL 2007 (Brechet, Hobson & Lasenby) | arXiv:0706.2367v1 HTML | HTML | 496,661 | `bb50bb6d0a3105f6afc2f102b361baf6e591e68a9b719479e4a06d85a997501d` | HTML text; Eqs. (1), (13), (18)–(22), (27), (29) |
| Popławski 2012 | arXiv:1111.4595v2 HTML | HTML | 191,309 | `299ce7513ae388001da50e606d1311161658769f5ea5c98aec76c1d938c79d85` | HTML text; Eqs. (1), (4), (9), (10) |
| Popławski 2016 | arXiv:1410.3881v2 HTML | HTML | 281,876 | `a82fa0e7ace58147fd4b3a558143041f20ab2d9fbada0419d2a4702a47fce27c` | HTML text; Eqs. (4)–(11) |
| Cubero & Popławski 2020 | arXiv:1906.11824v1 HTML | HTML | 183,987 | `76b48e4a29f56d204276a85826c4a23082027d174080683f15ef80e6b0344f7f` | HTML text; effective spin-fluid equations and `α = κ(ℏc)²/32` |

Citation links (for readers): OK 1987 *Class. Quantum Grav.* 4 (1987) 1633–1657 (received 18 March 1987; no DOI asserted here); BHL 2007 arXiv:0706.2367v1 / CQG 24 (2007) 6329; PBO 2017 = Ponomarev, Barvinsky & Obukhov, *Gauge Approach and Quantization Methods in Gravity Theory* (Nuclear Safety Institute of the Russian Academy of Sciences / Nauka, 2017, ISBN 978-5-02-040047-4; downloaded PDF contains Sec. 4.1 and Eqs. (4.6)–(4.7)); Popławski 2012 arXiv:1111.4595v2; Popławski 2016 arXiv:1410.3881v2 (ApJ 832, 96); Cubero & Popławski 2020 arXiv:1906.11824v1 (CQG 37, 025011).

## 2. Key equation transcriptions and verification notes

### OK 1987

- Eq. (3.23): `S^{αβ} = −(1/2) ρ b_i^α b_j^β μ^{ij}` (explicit 1/2; the negative sign is the source's convention).
- Eq. (3.24): Frenkel condition; Eq. (3.25): `S^μ_{αβ} = u^μ S_{αβ}`.
- Eq. (3.31): transport equation with a dotted index in the typeset source; the dot's exact semantics remain unresolved (C) and are not guessed here.

### PBO 2017

- Printed p. 61, Eq. (4.6): `S_{μν} = (1/2) ρ μ^{ij} b^i_μ b^j_ν` — visually verified from the page image and confirmed by extracted page text.
- Printed p. 61, Eq. (4.7): `ε^{eff} = ε − κc² S²`, `p^{eff} = p − κc² S²`, plus derivative-spin term in `T^{eff}_{μν}`; `S² := (1/2) S_{μν} S^{μν}`; `(κc²/8) ρ² μ^{ij} μ_{ij} = κc² S²`.
- Printed p. 75, Eq. (4.43): for the ideal Weyssenhoff fluid of fermions with **particle density** `ρ`, `S² = (1/2) S_{μν} S^{μν} = (ℏ²/8) ρ²`; averaging gives `⟨S²⟩ = ℏ²⟨ρ²⟩/8`. This value uses the OK/PBO-normalized `S` tensor (1/2 in Eq. 4.6) and therefore differs by a factor 4 from the Popławski-converted value `S² = (ℏ c n_f)²/32`; the discrepancy is classified **D (unresolved)**.
- Extraction note: the book PDF's embedded fonts do not map Greek letters/indices cleanly in plain text extraction; the page text was decoded via Python `pymupdf` with Unicode escapes, and Eqs. (4.6)/(4.7) were cross-checked visually on rendered page images. Only ASCII-safe transcriptions are stored in this release.

### BHL 2007 (arXiv:0706.2367v1)

- Eq. (1) / definition: `Q^λ_{μν} = Γ^λ_{[μν]}`.
- Eq. (18)–(20): spin tensor antisymmetry and Frenkel condition; Eq. (21): `Q^λ_{μν} = κ u^λ S_{μν}` (the HTML arXiv v1 uses `κ`; PBO restores `c` as `κc`).
- Eq. (22): `S² = (1/2) S_{μν} S^{μν} ≥ 0`; Eq. (27): `ρ_s = ρ − κS²`, `p_s = p − κS²`.
- No explicit `(ℏ c n_f)²/8` micro-average formula was found in the inspected arXiv v1 HTML.

### Popławski 2012/2016 and Cubero–Popławski 2020

- 2016 Eq. (5): `s_{ij}{}^k = s_{ij} u^k`, `s_{ij}u^j = 0`; Eq. (6): `G^{ij} = κ(ε − (1/4)κs²)u^i u^j − κ(p − (1/4)κs²)(g^{ij}−u^i u^j) − (1/2)κ(...)` derivative term; Eq. (7): `s² = (1/2)s_{ij}s^{ij} > 0`; Eq. (8): `s² = (1/8)(ℏ c n_f)²`; Eq. (9): `ε̃ = ε − α n_f²`, `p̃ = p − α n_f²`, `α = κ(ℏ c)²/32`.
- 2012: `s² = (1/2)s_{ik}s^{ik} = (1/8)n²` (ℏ=c=1) in the spin-fluid approximation; Dirac branch `⟨s²⟩ = 3/4 n²`, `ε̃ = −p̃ = −αn²`, `α = 9κ/16`.
- Cubero & Popławski 2020: spin-fluid `α = κ(ℏc)²/32`; bounce analysis.

## 3. Reproducibility of the audit

`scripts/normalization_audit.py` performs the symbolic conversion and invariant algebra without reading any external file, so its results do not depend on the presence of the third-party PDFs/HTML. The source hashes above allow an independent researcher who has lawful access to the same versions to verify that the equations transcribed here match the inspected files.
