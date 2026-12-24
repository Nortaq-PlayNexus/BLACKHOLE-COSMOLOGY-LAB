# Resolution of the spin micro-average factor (v12.2)

**Former status:** Class D unresolved — `1/8` (Popławski/PBO), `1/4` (fixed-magnitude spin-1/2), `3/4` (unpolarized quantum spin-1/2), and PBO's printed `S² = ℏ²ρ²/8` for the OK-normalized tensor; random orientation averaging was tested and found insufficient to explain `1/8`.

**v12.2 disposition (U-01, U-02): RESOLVED as a source convention/assumption, with the physical values derived explicitly.** There is no remaining derivation ambiguity: `1/8` is not derivable from standard spin-1/2 statistics; it is a literature assumption/convention, explicitly described as an assumption in Hehl et al. (1976). The numerical results remain convention-dependent, and the project retains `α = κ(ℏc)²/32` as the declared baseline convention.

Evidence: `scripts/micro_average_derivation.py` → `validation/micro_average_results.json`. Source PDF added to primary evidence: Hehl, von der Heyde, Kerlick & Nester, Rev. Mod. Phys. 48, 393 (1976), SHA-256 `a5aa872c97e88f2a5e72554974166e3c51c5b078889bcf8e531afda4b958bcb9`.

## 1. Explicit Dirac-spinor calculation

In the rest frame, Dirac representation, signature `(+---)`, `u^0 = 1`, explicit spinors for spin-up, spin-down, `x+`, `y+` give particle density `n = ψ̄γ⁰ψ = 2` (for the chosen normalization) and axial spin vector `s^i = (1/2) ψ̄ γ^i γ⁵ ψ` with `|s_vec| = n/2` in every pure spin state. Therefore

```text
s_vec² = n²/4      (ℏ = c = 1)
```

- **Popławski normalization** (`s_{ij}` spin-density tensor, `s_{ijk}=s_{ij}u_k`, `s² = (1/2)s_{ij}s^{ij}`): in the rest frame `s_{ij} = ±ε_{ijk}s_k`, so `s² = s_k s_k = s_vec² = n²/4`. With ℏ restored: **`s_P² = (ℏ n)²/4`** → `q = κ s_P²/4 = κ(ℏn)²/16`, i.e. `α = κ/16`.
- **OK 1987 / PBO normalization** (`S_{μν} = (1/2)ρ μ^{ij} b b`, `S² = (1/2)S_{μν}S^{μν} = (1/8)ρ² μ_{ij}μ^{ij}`): for spin vector magnitude ℏ/2, `μ_{ij}μ^{ij} = 2(ℏ/2)² = ℏ²/2`, so **`S_OK² = (ℏn)²/16`**. This is `s_P²/4` as required by `s_P = 2S_OK`.

## 2. What the literature `1/8` values require

| Formula | Consistency with a spin-1/2 particle of spin ℏ/2 | Required per-particle magnitude if interpreted literally |
| --- | --- | --- |
| Popławski 2016 Eq. (8): `s_P² = (1/8)(ℏcn)²` | **Half** the fixed-magnitude value `(ℏn)²/4` | `ℏ/(2√2)` instead of `ℏ/2` |
| PBO 2017 p. 75 Eq. (4.43): `S_OK² = (1/8)ℏ²ρ²` | **Twice** the fixed-magnitude value in OK normalization `(ℏn)²/16` | `μ_{ij}μ^{ij} = ℏ²` (`|μ| = ℏ/√2`) instead of `ℏ²/2` |
| Popławski-converted to OK normalization: `s_P²/4 = (ℏn)²/32` | Consistent with `s_P = 2S_OK` | — |
| PBO printed vs Popławski-converted | **Factor 4** (`(ℏn)²/8` vs `(ℏn)²/32`) | Unreconciled by any single spin magnitude |
| Unpolarized quantum Casimir: `Σ_i S_i² = 3ℏ²/4` per particle → `s_P² = 3(ℏn)²/4` | Different quantity (quantum second moment, not square of a mean spin density) | — |

Thus **PBO Eq. (4.43) is internally inconsistent with PBO Eq. (4.6) under the fixed spin-1/2 identification** (factor 2), and **also differs by factor 4 from the Popławski-converted value**. It cannot serve as an independent derivation of `S_OK² = (ℏn)²/8`; it is either an unstated convention or a factor slip in the source. This closes U-02.

## 3. Why random orientation averaging does not explain 1/8

For a fixed-length classical spin vector of magnitude `ℏ/2`, random orientations give `⟨s_i⟩ = 0` but preserve the squared magnitude per particle: `⟨|s|²⟩ = ℏ²/4`. The numerical check (200,000 random unit vectors) gives max mean component `1.4e-3` and mean squared length `1.000000000000`; `s_p²` remains `(ℏn)²/4`. Orientation averaging cannot reduce `1/4` to `1/8`.

The unpolarized quantum Casimir value `3/4` arises from `S_x²+S_y²+S_z² = (3/4)ℏ²` as an operator identity for spin-1/2, not from averaging a classical vector, and it is 3× the fixed-magnitude value (6× the literature `1/8`).

## 4. Primary-source confirmation that 1/8 is an assumption

Hehl, von der Heyde, Kerlick & Nester, *Rev. Mod. Phys.* **48**, 393 (1976), p. 409 (extracted from the downloaded PDF, SHA-256 above):

> "Certainly, the density of spin-squared for a completely polarized fluid scales as the inverse square of the volume. It is consistent with our view of spinning matter as a continuum to **assume** such a scaling for randomly oriented particles as well. Of course, such an assumption must be justified physically."

Popławski 2012/2016 cite Hehl et al. (1974), Gasperini (1986), Brechet et al. (2008), and Nurgaliev & Ponomariev (1983) for `s² = (1/8)(ℏcn_f)²`; the accessible sources state the result as an ideal-fluid/random-spin input without a first-principles derivation. The `1/8` factor is therefore a **source convention/assumption**, not an unsolved theoretical derivation.

## 5. Resolution and decision

- **U-01 (micro-average 1/8 vs 1/4 vs 3/4): RESOLVED as convention/assumption.**
  - Derived physical values: fixed-magnitude spin-1/2 → `s_P²=(ℏn)²/4` (`α=κ/16`, model M2); unpolarized quantum Casimir → `3(ℏn)²/4` (`α=3κ/16`, model M4).
  - Literature `1/8` → `α=κ/32` (model M1), retained as the **project baseline by convention** (source-consistent with Popławski 2016 / Cubero–Popławski 2020 and the published engine; reproduces the reference bounce `a_b=0.2` for the baseline parameters).
  - PBO printed `S²=ℏ²ρ²/8` → `α=κ/8` (model M3), retained only as a conditional model representing the printed source value; U-02 resolved as source inconsistency.
  - No remaining "unresolved micro-average" status: choosing among M1/M2/M3/M4 (or Dirac branch) is now an explicit convention decision for the researcher, not a missing derivation.
- **Impact:** all v12.1 model numbers stand; the interpretation changes from "Class D unresolved" to "source-convention assumption resolved; alternatives derived and conditional". Future work adopting a different micro model should switch to the corresponding `α` (M2 doubles `q`, M3 quadruples, M4 sextuples relative to baseline at fixed `n0²`) or derive a different `n0` if a first-principles micro model is specified.
