# Spin-normalization derivation and convention comparison (v12.1, 2026-12-25)

**Scope.** This document resolves the spin-normalization discrepancy left open in the v12.0.0 remediation. It compares the primary source equations of Obukhov & Korotky (1987, OK), Brechet, Hobson & Lasenby (2007, BHL), Ponomarev, Barvinsky & Obukhov (2017, PBO), and Popławski (2012, 2016; Cubero & Popławski 2020), gives an explicit conversion table, classifies the factor-4 discrepancy as **Class B normalization conversion** (with a separate transcription/mixed-convention error in v12.0.0 GAP-7, C-025), and separately investigates the 1/8 vs 1/4 spin-average factor, which remains **Class D unresolved**.

All symbolic checks are in `scripts/normalization_audit.py` and `validation/normalization_results.json`; source-file hashes are in `SOURCE_EVIDENCE_AND_HASHES.md`.

## 1. Primary-source equations inspected

### 1.1 Obukhov & Korotky 1987 (CQG 4, 1633; local PDF + OCR)

- Eq. (3.23) (OCR, typeset PDF check recommended for micro details; the factor 1/2 is explicit):
  `S^{αβ} = −(1/2) ρ b_i^α b_j^β μ^{ij}` — the spin density tensor carries an explicit 1/2 and is density-weighted (`ρ`).
- Eq. (3.24): Frenkel-type condition; Eq. (3.25): `S^μ_{αβ} = u^μ S_{αβ}` (spin current).
- Eq. (3.31): spin transport equation (dotted index in the typeset source; semantics of the dot remain C).

### 1.2 Brechet, Hobson & Lasenby 2007 (BHL; CQG 24, 6329; arXiv:0706.2367v1)

- Torsion definition: `Q^λ_{μν} = Γ^λ_{[μν]}` (1/2-antisymmetrised connection).
- Eq. (13): algebraic Cartan torsion equation.
- Eq. (18)–(20): spin tensor `S_{μν} = −S_{νμ}`, Frenkel condition `S_{μν} u^ν = 0`.
- Eq. (21): `Q^λ_{μν} = κ u^λ S_{μν}` (with `c = 1`; PBO restores `c`).
- Eq. (22): `S² = (1/2) S_{μν} S^{μν} ≥ 0`.
- Eq. (27): `ρ_s = ρ − κ S²`, `p_s = p − κ S²` (effective energy density/pressure).

### 1.3 Ponomarev, Barvinsky & Obukhov 2017 book (PBO 2017; downloaded PDF)

Full citation: V. N. Ponomarev, A. O. Barvinsky, Yu. N. Obukhov, *Gauge Approach and Quantization Methods in Gravity Theory*, Nuclear Safety Institute of the Russian Academy of Sciences / Nauka, 2017, ISBN 978-5-02-040047-4.

- Eq. (1.3): `Q^λ_{μν} = Γ^λ_{[μν]}` (same 1/2-antisymmetrised convention).
- Eq. (4.6), printed p. 61 (visually verified and text-extracted):
  `S_{μν} = (1/2) ρ μ^{ij} b^i_μ b^j_ν` (explicit 1/2, density-weighted; Frenkel condition by construction).
- Eq. (4.7), printed p. 61:
  `T^{eff}_{μν} = p^{eff} g_{μν} + (p^{eff}+ε^{eff}) u_μ u_ν + 2c (u^α u^β − g^{αβ}) ∇_α (u_{(μ} S_{ν)β})`,
  with `ε^{eff} = ε − κc² S²`, `p^{eff} = p − κc² S²`, and (p. 61)
  `(κc²/8) ρ² μ^{ij} μ_{ij} = κc² S²`, `S² := (1/2) S_{μν} S^{μν}`.
- Eq. (4.43), printed p. 75 (text-extracted from the book PDF): for the ideal Weyssenhoff fluid of fermions with **particle density** `ρ`,
  `S² = (1/2) S_{μν} S^{μν} = (ℏ²/8) ρ²`, and after averaging `⟨S²⟩ = ℏ²⟨ρ²⟩/8`.

### 1.4 Popławski 2012 (arXiv:1111.4595v2) and 2016 (arXiv:1410.3881v2)

- 2012 Eq. (1): Cartan torsion equation `(1/2) κ s^j_{ik}` (torsion proportional to `−(κ/2) s`, Frenkel trace zero).
- 2012: spin-fluid approximation `s_{ijk} = s_{ij} u_k`, `s_{ij} u^j = 0`; spin-density contribution behaves as stiff matter `ε̃ = p̃ = −(1/4) κ s²` with
  `s² = (1/2) s_{ik} s^{ik} = (1/8) n²` (units `ℏ = c = 1`), attributed to Hehl, von der Heyde & Kerlick [8,9].
- 2012 Eq. (10): Dirac-field branch: `⟨s²⟩ = (3/4) n²` and `ε̃ = −p̃ = −α n²`, `α = (9/16) κ` (different energy-momentum structure; positive pressure correction, `p_eff = p + q_D`).
- 2016 Eq. (4)–(6): `σ_{ij} = c Π_i u_j − p(g_{ij}−u_i u_j)`, `s_{ij}{}^k = s_{ij} u^k`, `s_{ij} u^j = 0`, and
  `G^{ij} = κ(ε − (1/4) κ s²) u^i u^j − κ(p − (1/4) κ s²)(g^{ij} − u^i u^j) − (1/2) κ (δ^l_k + u_k u^l)(s^{ki} u^j + s^{kj} u^i)_{:l}`.
- 2016 Eq. (7): `s² = (1/2) s_{ij} s^{ij} > 0`.
- 2016 Eq. (8): `s² = (1/8)(ℏ c n_f)²`, `n_f` = fermion number density.
- 2016 Eq. (9): `ε̃ = ε − α n_f²`, `p̃ = p − α n_f²`, `α = κ(ℏ c)²/32`.
- Cubero & Popławski 2020 (arXiv:1906.11824v1): retains `α = κ(ℏ c)²/32` for the spin-fluid branch.

## 2. The factor-4 discrepancy: Class B normalization conversion

### 2.1 Torsion-to-spin conversion

Both BHL 2007 Eq. (21) and PBO 2017 Eq. (4.7)/text use

```text
Q^λ_{μν} = κ c u^λ S_{μν},          Q^λ_{μν} = Γ^λ_{[μν]}.
```

Popławski 2012 Eq. (1) (and 2016 context) uses the same 1/2-antisymmetrised torsion with

```text
T^j_{ik} ∝ −(κ/2) s^j_{ik},           s^j_{ik} = s_{ij} u_k  (Frenkel trace zero).
```

Equating the same geometric torsion (`c = 1`, magnitude; sign is index-order convention):

```text
−(κ/2) s_{ik} = κ S_{ik}   =>   s_P = −2 S_OK/BHL/PBO,   |s_P| = 2 |S_OK|.
```

Hence the quadratic invariants satisfy

```text
s_P² = (1/2) s_{ij} s^{ij} = 4 S_OK²,          S_OK² = (1/2) S_{μν} S^{μν}.
```

### 2.2 Effective correction equality

```text
q_Pop = (1/4) κ s_P² = (1/4) κ (4 S_OK²) = κ S_OK² = q_BHL = q_PBO.
```

Symbolic check (`normalization_results.json → effective_corrections.equal = true`): `(κ/4)·(4 S²) − κ S² = 0`.

**Therefore the factor 4 between Popławski's `q=(κ/4)s²` and BHL/PBO's `q=κS²` is not a mathematical error: it is the Class B conversion `s_P = 2 S_OK`.** The factors 1 and 1/2 are explicit in the primary sources: PBO Eq. (4.6) and OK Eq. (3.23) define `S` with `1/2`, while Popławski's `s_{ij}` (spin-density tensor in `s_{ij}u^k`) has no 1/2. The conversion `s_P = 2S` reconciles them exactly.

### 2.3 Project tensor and the v12.0.0 mixed-convention error (C-025)

The project defines `S^{μν} = (1/2) σ^{ij} b_i^μ b_j^ν` and maps `σ^{ij} = −ρ μ^{ij}` (Phase 64), so `S_proj = S_OK = S_BHL = S_PBO` and `S_proj² = σ_A²/8` (Definition A, `σ_A² = σ_{ij}σ^{ij}`), or `σ̃²/4` (Definition B, `σ̃² = (1/2)σ_{ij}σ^{ij}`).

The v12.0.0 `THEORETICAL_GAPS_ASSESSMENT.md` (Gap 7) and `CORRECTIONS_AND_RECALCULATION_REGISTER.md` (C-024) stated:

```text
S² = s² = σ²/8 = (ℏ c n_f)²/8        (v12.0.0, superseded)
```

This is a **mixed-convention transcription error (Class C in the remediation text)**: it sets the Popławski scalar `s_P²` equal to the OK-normalized scalar `S_proj²` and then assigns `(ℏcn_f)²/8` to both. Using `s_P = 2 S_proj`:

```text
s_P² = (ℏ c n_f)²/8  =>  S_proj² = s_P²/4 = (ℏ c n_f)²/32,
σ_A² = 8 S_proj² = (ℏ c n_f)²/4,
q = κ s_P²/4 = κ S_proj² = κ (ℏ c n_f)²/32 = α n_f²,   α = κ (ℏ c)²/32.
```

The numerical coefficient `α = κ(ℏc)²/32` used by the project is unchanged and matches Popławski 2016 / Cubero–Popławski 2020; only the v12.0.0 label `S² = s² = ... = (ℏcn_f)²/8` was wrong and is superseded by **C-025**. The proper OK-normalized value is `S_proj² = (ℏcn_f)²/32`.

## 3. Classification of the discrepancy (A / B / C / D)

| Candidate explanation | Class | Verdict |
| --- | --- | --- |
| Factor 4 between `q=κs_P²/4` (Popławski) and `q=κS²` (BHL/PBO/OK) is an algebra/physics error in one source | **Class A (genuine error)** | **Rejected.** Equating the same torsion gives `s_P = 2S`; then `(κ/4)s_P² = κS²` identically. |
| Factor 4 is a normalization conversion between the Popławski spin-density tensor `s_{ij}` and the OK/BHL/PBO tensor `S_{μν}` | **Class B (normalization conversion)** | **Confirmed.** `s_P = 2 S_OK`; `s_P² = 4 S_OK²`; `q_Pop = q_BHL = q_PBO`. |
| `S² = s² = (ℏcn_f)²/8` in v12.0.0 GAP-7 / C-024 | **Class C (transcription/mixed-convention error in remediation text)** | **Confirmed and corrected** in C-025. `S_proj² = (ℏcn_f)²/32` when `s_P² = (ℏcn_f)²/8`. |
| Micro-average value `1/8` vs fixed-magnitude `1/4` vs quantum `3/4`; PBO printed `S_OK² = ℏ²ρ²/8` vs Popławski-converted `(ℏcn_f)²/32` | **Class D (unresolved source/microscopic ambiguity)** | **Open.** See §4. Results depending on a micro average are conditional. |

## 4. Separate investigation: 1/8 vs 1/4 (and PBO's printed 1/8 of S)

### 4.1 Source values

| Source | Printed micro relation | Tensor normalization | Converted to Popławski `s_P²` | Converted to OK-normalized `S_OK²` | Relative `q` (same `κ`, `n_f`) |
| --- | --- | --- | --- | --- | --- |
| Popławski 2016 Eq. (8) / Cubero–Popławski 2020 | `s_P² = (1/8)(ℏ c n_f)²` | `s_P` (no 1/2) | `(ℏcn)²/8` | `(ℏcn)²/32` | 1 (baseline) |
| PBO 2017 p. 75 Eq. (4.43) | `S² = (1/8) ℏ² ρ²` (ρ = particle density) | `S` (1/2 in Eq. 4.6) | `4 S² = (ℏρ)²/2` | `(ℏρ)²/8` | 4 |
| Fixed-magnitude classical spin-1/2 (`\|s\|=ℏ/2` per particle, random orientations) | `s_vec² = (ℏ/2)² n²` | `s_P` | `(ℏcn)²/4` | `(ℏcn)²/16` | 2 |
| Unpolarized quantum spin-1/2 (Casimir `⟨S_x²+S_y²+S_z²⟩ = 3ℏ²/4`) | `s_P² = (3/4)(ℏcn)²` | `s_P` | `3(ℏcn)²/4` | `3(ℏcn)²/16` | 6 |
| Popławski 2012 Dirac-field branch | `⟨s²⟩ = (3/4) n²`, `ε̃=−p̃=−(9/16)κn²` | Dirac matter action | different tensor/action | — | 18 (`p_eff = p + q_D`, separate thermodynamics) |

### 4.2 Why random orientation averaging does not explain 1/8 vs 1/4

For a particle with fixed spin pseudovector magnitude `|s| = ℏ/2`, each particle satisfies `|s|² = ℏ²/4` regardless of its orientation. An ensemble average over random orientations gives `⟨s_i⟩ = 0` (so the linear spin density vanishes), but it preserves the quadratic invariant per particle:

```text
⟨|s|²⟩ = (1/N) Σ_a |s_a|² = ℏ²/4  ⇒  s_vec,density² = (ℏ/2)² n² = (ℏcn)²/4  (ℏ=c=1).
```

Thus random orientation averaging **cannot** turn `1/4` into `1/8`; it only removes cross terms/first moments. Obtaining `s_P² = (ℏcn)²/8` from a spin-1/2 particle requires either (i) a spin-bivector normalization with an extra factor 1/2 (e.g., `s_{ij} = (1/2) ρ μ_{ij}` or `s² = (1/2)s_{ij}s^{ij}` with a different `s_{ij}` normalization), (ii) a per-particle spin magnitude `ℏ/(2√2)`, (iii) a statistical ensemble with variable magnitude (e.g., a non-pure/dephased mixture with different moments), or (iv) a different microscopic current/action. None of these is derived from the primary texts inspected here; Popławski 2012/2016 cite the spin-fluid approximation of Hehl, von der Heyde & Kerlick [8,9] without deriving 1/8 from a micro action, and PBO p. 75 states the ideal-fluid result directly and refers to [7,88,120]. The PBO printed `S² = ℏ²ρ²/8` is 4× the Popławski-converted `S_OK² = (ℏcn)²/32`; under `s_P = 2S_OK` it corresponds to `s_P² = (ℏρ)²/2`, not `(ℏρ)²/8`.

**Conclusion (Class D): the micro-average factor is unresolved.** Decision: keep the Popławski/Cubero convention `s_P² = (ℏ c n_f)²/8`, `α = κ(ℏ c)²/32` as the **project baseline** (matching the existing application engine and published phases), and compute every defensible alternative separately (`COSMOLOGY_MODELS_V12_1.md`). No averaging argument is used to claim that `1/8` is derived.

## 5. Explicit conversion table

| Quantity | OK 1987 | BHL 2007 (arXiv:0706.2367v1) | PBO 2017 | Popławski 2012/2016 | Project (v12.1) | Relation |
| --- | --- | --- | --- | --- | --- | --- |
| Definition of torsion | OK uses metric-compatible connection with antisymmetric part | `Q^λ_{μν}=Γ^λ_{[μν]}` | `Q^λ_{μν}=Γ^λ_{[μν]}` (Eq. 1.3) | `S^k_{ij}=Γ^k_{[ij]}`-type (1/2) | — (not independently derived) | same 1/2-antisymmetrised torsion |
| Spin density tensor | `S^{αβ}=−(1/2)ρ b b μ^{ij}` (Eq. 3.23) | `S_{μν}` antisymmetric, Frenkel Eq. (18)–(20) | `S_{μν}=(1/2)ρ μ^{ij} b b` (Eq. 4.6, p. 61) | `s_{ij}` (no 1/2), `s_{ij}u^j=0` (2016 Eq. 5) | `S^{μν}=(1/2)σ^{ij} b b`; `σ=−ρμ` (Phase 64) | `s_P = 2 S_OK`; `S_proj = S_OK` |
| Spin current | `S^μ_{αβ}=u^μ S_{αβ}` (Eq. 3.25) | `S^λ_{μν}=u^λ S_{μν}` | `S^λ_{μν}=u^λ S_{μν}` | `s_{ij}{}^k=s_{ij}u^k` (2016 Eq. 5) | `S^{μν} u_ν=0` | consistent |
| Torsion–spin coupling | Cartan algebraic (variational Weyssenhoff) | `Q^λ_{μν}=κ u^λ S_{μν}` (Eq. 21) | `Q^λ_{μν}=κc u^λ S_{μν}` | `∝ −(κ/2) s^j_{ik}` (2012 Eq. 1) | effective `q` from source conventions | `s_P = 2S` (magnitude; sign = index order) |
| Spin scalar invariant | — (formal) | `S²=(1/2)S_{μν}S^{μν}` (Eq. 22) | `S²:=(1/2)S_{μν}S^{μν}` (p. 61) | `s²=(1/2)s_{ij}s^{ij}>0` (2016 Eq. 7) | `S²=(1/2)S_{μν}S^{μν}=σ_A²/8=σ̃²/4` | `s_P² = 4 S_proj²` |
| Effective correction | variational effective spin fluid (Eq. 3.26) | `ρ_s=ρ−κS²`, `p_s=p−κS²` (Eq. 27) | `ε_eff=ε−κc²S²`, `p_eff=p−κc²S²` (Eq. 4.7) | `ε̃=ε−(1/4)κs²`, `p̃=p−(1/4)κs²` (2016 Eq. 6, 9) | `ρ_eff=ρ−q`, `p_eff=p−q`, `q=αn_f²` | `(κ/4)s_P² = κS_OK²`; with `c`: `(κ/4)s_P² = κc² S_OK²` |
| Micro average | none in inspected text | none explicit in arXiv v1 | `S²=ℏ²ρ²/8` (p. 75 Eq. 4.43) | `s_P²=(1/8)(ℏcn_f)²` (2016 Eq. 8) | baseline uses Popławski/Cubero | **D**: after conversion PBO printed is 4× Popławski; 1/8 vs 1/4 vs 3/4 unresolved |
| Resulting `α` (defined by `q=α n_f²`) | — | no explicit micro formula in arXiv v1 | `κc²ℏ²/8 = 4α_baseline` | `κ(ℏc)²/32` (baseline) | `α_baseline = κ(ℏc)²/32`; alternatives `κ/16`, `κ/8`, `3κ/16`, `9κ/16` | see `COSMOLOGY_MODELS_V12_1.md` |

*Note on BHL:* BHL 2007 does not print the `(ℏcn)²/8` micro formula in the inspected arXiv v1. The authoritative baseline `α = κ(ℏc)²/32` comes from Popławski 2016 Eq. (9) and Cubero–Popławski 2020.

## 6. Limits of this derivation

- `s_P = 2S` follows from matching the **torsion equations** in the stated conventions (`Q = Γ_[ ]`, Frenkel trace zero, `c` restored). Sign/index-order conventions differ between papers; only the magnitude (factor 2 in the tensor, factor 4 in the quadratic invariant) is used.
- The micro-average `1/8` is **not derived** here; it remains Class D. `α = κ(ℏc)²/32` is the project baseline convention, not a first-principles result.
- PBO 2017 Eq. (4.43) uses `ρ` for particle density (not mass density), as stated in the extracted text; the comparison with `n_f` is therefore like-for-like in the number density.
- No copyrighted source text is redistributed in the release; hashes and short equation transcriptions are recorded for provenance.
