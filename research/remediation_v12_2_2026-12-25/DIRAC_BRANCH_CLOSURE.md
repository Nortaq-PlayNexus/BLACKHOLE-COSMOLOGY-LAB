# Closure of the Dirac-spinor branch (v12.2)

**Former status (v12.1, C):** the Dirac-spinor branch used raw radiation scaling (`ε ∝ a⁻⁴`, `n ∝ a⁻³`) with `ρ_eff = ε − α_D n²`, `p_eff = p + α_D n²`, `α_D = 9κ/16`; continuity had residual `6H q_D ≠ 0`, so no bounce numbers were claimed and the branch was said to require a Cubero–Popławski temperature law.

**v12.2 disposition (U-03): RESOLVED within the Popławski 2012 source model (Eqs. 11–26).** The temperature-law closure is already given in Popławski 2012: it makes continuity exact, yields a finite critical temperature `T_cr` and minimum scale factor `a_cr > 0`, and gives the closed-form parametric bounce with a velocity jump `v` (Eq. 24). **Important caveat:** the bounce is a **cusp** (`a(t) ≈ a_cr + v|t|`): `ȧ` jumps from `−v` to `+v`, `ä` contains a delta at the bounce, and the classical FLRW curvature is distributional/undefined there. It is therefore **not** a smooth `C²` regular bounce; it removes the continuity obstruction and the `a→0` singularity of the effective scale factor but does not provide smooth curvature regularity.

Evidence: `scripts/dirac_branch_closure.py` → `validation/dirac_branch_results.json`.

## 1. Source equations (Popławski 2012, arXiv:1111.4595v2, Eqs. 11–26)

Matter content (ultrarelativistic Dirac fermions in kinetic equilibrium):

```text
ε(T) = h_* T⁴,    p(T) = ε/3,    n(T) = h_n T³
ρ_eff = ε − α_D n²,    p_eff = p + α_D n²,    α_D = 9κ/16
```

Friedmann (early universe, `k` negligible in the source analysis):

```text
ȧ² + k = (κ/3)(ε − α_D n²) a²
ȧ² + 2aä + k = −κ(p + α_D n²) a²
```

Continuity `d((ε − α_D n²)a³)/dt + (p + α_D n²)d(a³)/dt = 0` becomes

```text
(1/T − 3 α_D h_n² T/(2h_*)) dT + da/a = 0
⇒ a(T) = (a_r T_r / T) exp(3 α_D h_n² T² / (4h_*)).
```

Critical temperature (minimum of `a(T)`), stationary temperature, and minimum scale factor:

```text
T_cr = sqrt(2h_* / (3 α_D h_n²)),      T_st = sqrt(h_* / (α_D h_n²)) = sqrt(3/2) T_cr
a_cr = (a_r T_r) sqrt(3 e α_D h_n² / (2h_*)) = (a_r T_r) sqrt(e)/T_cr > 0
```

## 2. Symbolic verification (`dirac_branch_results.json`)

| Check | Result |
| --- | --- |
| Continuity coefficient `dρ_eff/dT + 3(ρ_eff+p_eff) d ln a/dT` | **identically 0** (`continuity_holds_identically = true`) |
| Parametric solution with Eq. (19) satisfies Friedmann `H²=(κ/3)ρ_eff` | **true** (`eq19_H2_matches_friedmann = true`) |
| Bounce velocity squared from Friedmann at `T_cr` equals Eq. (24) `(32e/243)(h_*/h_n)² (a_r T_r)²` | **true** (`eq24_velocity_check = true`), symbolic equality |
| `T_cr/T_st` | `sqrt(2/3)` |
| NEC `ρ_eff+p_eff` | `4h_*T⁴/3 > 0` (holds) |
| SEC `ρ_eff+3p_eff` | `2h_*T⁴ + 2α_D h_n² T⁶ > 0` (holds; spin enhances attraction) |
| At `T_cr`: `ρ_eff = 4h_*³/(27α_D²h_n⁴)`, `p_eff = 4h_*³/(9α_D²h_n⁴)` | `p_eff/ρ_eff = 3` → **DEC violated**; WEC/NEC/SEC hold |
| Cusp expansion from Eqs. (20)–(22) | `t−t_b ∝ h²`, `a−a_cr ∝ h²` (`h = η−η_cr`), so `a−a_cr ≈ v|t−t_b|`; leading slope matches `v` numerically to `3.5e-16` |

## 3. Numerical example (Planck units, `κ = 1`, `G = ℏ = c = k_B = 1`)

Degrees of freedom for the Standard Model at high temperature: `g_b = 28`, `g_f = 90`, so `g_* = 106.75`, `g_n = (3/4)g_f = 67.5`, `h_* = (π²/30)g_* = 35.1193423`, `h_n = (ζ(3)/π²)g_n = 8.22108341`. Set `A = a_r T_r = 1` (arbitrary reference normalization). With `α_D = 9/16`:

| Quantity | Value |
| --- | --- |
| `T_cr` | 0.7847606893 |
| `T_st` | 0.9611316295 |
| `T_cr/T_st` | 0.816496581 (`√(2/3)`) |
| `a_cr/(a_r T_r)` | 2.1009223490 |
| `T_cr a_cr/(a_r T_r)` | 1.6487212707 (`√e`) |
| `v/(a_r T_r)` from Friedmann | 2.5558561876 |
| `v/(a_r T_r)` from Eq. (24) | 2.5558561876 (relative difference `1.7e-16`) |
| `ρ_eff(T_cr)` | 4.43990911 |
| `p_eff(T_cr)` | 13.31972732 |
| `p_eff/ρ_eff` at bounce | 3.0 (DEC violated) |
| NEC / SEC at bounce | 17.7596364 / 44.3990911 (both positive) |
| Cusp slope from parametric series vs `v` | relative difference `3.5e-16` |

## 4. Cusp vs smooth bounce — what is and is not resolved

- **Resolved:** continuity of the Dirac branch is exact with the source temperature law (removing the `6Hq_D` obstruction); the effective energy density vanishes at `T_st > T_cr` but the temperature law turns around at `T_cr < T_st`, so `a(T)` has a minimum `a_cr > 0`; the resulting parametric solution has `a ≥ a_cr`; the velocity jump at the bounce matches Eq. (24).
- **Not resolved / caveat:** near the bounce `a(t) = a_cr + v|t−t_b| + O((t−t_b)²)` is a cusp. Thus `ȧ` is discontinuous (`−v` to `+v`), `ä = 2v δ(t−t_b) + …`, `H = ȧ/a` jumps, and classical FLRW curvature invariants (`R`, `R_{μν}R^{μν}`, `K`) contain delta/distributional terms at the bounce. The effective metric is continuous but **not `C¹` at the bounce**, so this is **not a smooth classical regular bounce**. The energy conditions: NEC, SEC, WEC hold; DEC is violated at the bounce (unlike the spin-fluid branch, where NEC/SEC/WEC/DEC are all violated).
- **Non-claims:** this is the source-model effective thermodynamic closure only (no full torsionful PDE, no stability, no inhomogeneous or black-hole interior claim). The v12.1 caveat "requires Cubero–Popławski temperature law" is superseded: Popławski 2012 Eqs. (11)–(26) already provide the needed closure; Cubero–Popławski 2020 treats the spin-fluid branch, not this Dirac branch.
