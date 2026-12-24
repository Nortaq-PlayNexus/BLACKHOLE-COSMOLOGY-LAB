# Recalculated cosmological models per spin-normalization convention (v12.1)

**Scope and model classification.** These are **effective homogeneous fluid truncations** (perfect fluid + algebraic spin-spin correction `q = α n_f²`, `n_f ∝ a⁻³`, random-spin/ideal Weyssenhoff fluid after torsion elimination), not complete torsionful Einstein–Cartan spacetime solutions. Torsion is not evolved: it is eliminated algebraically into `q`, the spin current is assumed Frenkel and ideal, and the effective fluid is assumed to obey the Friedmann and acceleration equations with `ρ_eff = ρ − q`, `p_eff = p − q`. Curvature invariants quoted below are those of the effective FLRW metric, not of a Riemann–Cartan solution with independent torsion. Nothing here is a proof of nonlinear stability, inhomogeneous regularity, strong hyperbolicity, or a black-hole interior universe.

Symbolic derivation and numerical integration: `scripts/cosmology_models_v12_1.py` → `validation/cosmology_models_results.json`.

## 1. Equations

Units: `8πG = κ`, `c = 1` in the numeric benchmark; `ℏ` retained in `α`.

```text
ρ(a)  = ρ_m0 a⁻³ + ρ_r0 a⁻⁴ + ρ_vac
p(a)  = ρ_r0 a⁻⁴ / 3 − ρ_vac
n_f(a)= n0 a⁻³
q(a)  = α n_f² = α n0² a⁻⁶          (torsion/spin-spin contribution; positive for α > 0)
ρ_eff = ρ − q,        p_eff = p − q
H²    = κ ρ_eff / 3 − k/a² + Λ/3
ä/a   = −κ (ρ_eff + 3 p_eff) / 6 + Λ/3 = −κ (ρ + 3p − 4q) / 6 + Λ/3
```

SymPy checks (`cosmology_models_results.json → symbolic`):

- Effective continuity is identically satisfied: `d(ρ_eff)/dt + 3H(ρ_eff + p_eff) = 0` for arbitrary `ρ_m0, ρ_r0, ρ_vac, α, n0`.
- Small-`a` limit: `lim_{a→0} a⁶ H² = −α κ n0² / 3 < 0` for `α > 0` (spin term dominates and forbids `a → 0`).
- At a turning point `H = 0` with `Λ = 0`, acceleration requires
  `ä/a = −κ(ρ + 3p − 4q)/6 > 0  ⇔  4q > ρ + 3p`.
  With `Λ ≠ 0`, replace the right-hand side by `4q > ρ + 3p − 2Λ/κ` (i.e. `−κ(ρ+3p−4q)/6 + Λ/3 > 0`).
- Constraint preservation: writing the background as the regular first-order system `ȧ = aH`, `Ḣ = −κ(ρ_eff+p_eff)/2 + k/a²`, the Friedmann constraint `C = H² − [κρ_eff/3 − k/a² + Λ/3]` satisfies `Ċ = 0` identically. Numerically the ODE integration residual is recorded per model.

### Flat radiation benchmark (`k = 0`, `Λ = 0`, `ρ_r0 = 1`)

```text
H² = κ (ρ_r0 a⁻⁴ − q0 a⁻⁶)/3,     q0 = α n0²
H = 0  ⇒  a_b = sqrt(q0 / ρ_r0),  q_b = q0 a_b⁻⁶ = ρ_r0 a_b⁻⁴ = ρ_b
ä/a at bounce = κ q_b / 3 > 0,    ä(bounce) = κ q_b a_b / 3
t_b = ∫_{a_b}^{1} da / (a |H(a)|)  (contracting branch from a=1, H<0, to H=0)
R = −6(Ḣ + H²) = −2κ q_b  (at bounce, flat FLRW)
Ric² = R_{μν}R^{μν} = 12 (ä/a)²,   Kretschmann K = 12 (ä/a)² (H=0, k=0),   Weyl² = 0
NEC = ρ_eff + p_eff = 4ρ_r/3 − 2q  →  at bounce: −2ρ_b/3 < 0
SEC = ρ_eff + 3p_eff = 2ρ_r − 4q   →  at bounce: −2ρ_b < 0
WEC holds iff ρ_eff ≥ 0 and NEC ≥ 0; DEC holds iff ρ_eff ≥ |p_eff|  →  both violated at bounce
```

`a_b` is **derived** from `(q0, ρ_r0)`, not assumed to be 0.2. Only the baseline convention with `q0 = 0.04`, `ρ_r0 = 1` yields `a_b = 0.2`.

## 2. Defensible conventions and benchmark parameters

`n0²` is held fixed across models: `n0² = 0.04/(κ/32) = 1.28/π ≈ 0.0509295818` with `κ = 8π ≈ 25.13274123`. Thus `q0 = 0.04 × (α/(κ/32)) = 0.04, 0.08, 0.16, 0.24`.

| Model | Convention | `α` | `α/(κ(ℏc)²)` | Ratio to baseline | `q0` (fixed `n0²`) | Status |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | Popławski 2016 / Cubero–Popławski 2020 baseline (`s_P²=(ℏcn)²/8`, converted `S_OK²=(ℏcn)²/32`) | `κ(ℏc)²/32` | `1/32` | 1 | 0.04 | **Project baseline**; micro 1/8 is a convention (Class D) |
| M2 | Fixed-magnitude classical spin-1/2 (`\|s\|=ℏ/2` per particle; random orientations; `s_P²=(ℏcn)²/4`) | `κ(ℏc)²/16` | `1/16` | 2 | 0.08 | Defensible micro convention; conditional |
| M3 | PBO 2017 p. 75 printed ideal-fluid value (`S_OK²=ℏ²ρ²/8` with OK-normalized `S`) | `κ(ℏc)²/8` | `1/8` | 4 | 0.16 | Printed source value; conflicts with Popławski conversion (Class D) |
| M4 | Unpolarized quantum spin-1/2 Casimir (`Σ_i⟨S_i²⟩=3ℏ²/4`; `s_P²=3(ℏcn)²/4`) in the random-spin Weyssenhoff effective fluid | `3κ(ℏc)²/16` | `3/16` | 6 | 0.24 | Conditional; different micro averaging |
| — (Dirac branch) | Popławski 2012 Eq. (10) Dirac spinor (`α_D=9κ/16`, `p_eff=p+q_D`) | `9κ/16` | `9/16` | 18 | — | Different action/thermodynamics; **no bounce numbers claimed** (see §5) |

## 3. Quantitative comparison at the bounce (flat radiation benchmark)

All values from `validation/cosmology_models_results.json`; `t_b` from high-accuracy quadrature and independently by `solve_ivp` event detection (differences below 1e-10 in the table's rounding).

| Quantity | M1 (`1/32`) | M2 (`1/16`) | M3 (`1/8`) | M4 (`3/16`) |
| --- | --- | --- | --- | --- |
| `α` | 0.785398 | 1.570796 | 3.141593 | 4.712389 |
| `q0` | 0.04 | 0.08 | 0.16 | 0.24 |
| `H0` (a=1, contraction) | −2.835926 | −2.776216 | −2.652766 | −2.523284 |
| `a_b` (analytic) | 0.2 | 0.282842712475 | 0.4 | 0.489897948557 |
| `t_b` (quadrature) | 0.185097309662 | 0.192439718294 | 0.201630906793 | 0.206171437778 |
| `t_b` (solve_ivp event) | 0.185097309662 | 0.192439718294 | 0.201630906793 | 0.206171437778 |
| `ρ_b = q_b` | 625 | 156.25 | 39.0625 | 17.361111 |
| `p_b` | 208.333333 | 52.083333 | 13.020833 | 5.787037 |
| `ρ_eff(b)` / `p_eff(b)` | 0 / −416.666667 | 0 / −104.166667 | 0 / −26.041667 | 0 / −11.574074 |
| `ä/a` (bounce) | 5235.98776 | 1308.99694 | 327.249235 | 145.444104 |
| `ä` (bounce) | 1047.19755 | 370.240245 | 130.899694 | 71.252768 |
| Ricci scalar `R` | −31415.9265 | −7853.98163 | −1963.49541 | −872.664626 |
| `Ric² = K` | 3.28986813e8 | 2.05616758e7 | 1.28510474e6 | 2.53847850e5 |
| `Weyl²` | 0 | 0 | 0 | 0 |
| NEC at bounce | −416.666667 | −104.166667 | −26.041667 | −11.574074 |
| SEC at bounce | −1250 | −312.5 | −78.125 | −34.722222 |
| WEC / NEC / SEC / DEC at bounce | violated | violated | violated | violated |
| Max `|constraint residual|` (ODE, a from 1 to `a_b`) | 7.6e-9 | 2.1e-9 | 2.6e-10 | 2.6e-11 |
| Continuity residual (analytic) | 0 | 0 | 0 | 0 |

Energy conditions: at every bounce `ρ_eff = 0` and `p_eff = −2ρ_b/3 < 0`, so NEC, SEC, WEC and DEC are all violated at the bounce. During contraction the NEC and SEC are positive at `a = 1` (ordinary radiation dominates) and cross zero before the bounce; minimum NEC/SEC occur at the bounce. This is the standard effective spin-fluid bounce mechanism (spin-spin repulsion violates the singularity-theorem energy conditions), not a claim of a fully consistent torsionful EC solution.

Sensitivity: at fixed `n0²`, increasing the micro coefficient by a factor `r` multiplies `q0` by `r`, so `a_b ∝ √r` (0.2 → 0.2828 → 0.4 → 0.4899), while the bounce redshift `1/a_b`, `ρ_b`, `|R|`, `Ric² = K` and `|NEC|`, `|SEC|` all decrease strongly (roughly as `r⁻²` to `r⁻³`). `t_b` is only weakly sensitive (0.1851 → 0.2062). At fixed `α`, rescaling `n0` by the same factor produces the same background: the effective homogeneous model cannot separate the micro coefficient from the spin density normalization without an independent `n0` determination.

**Baseline reference:** for M1 (`α = κ/32`, `q0 = 0.04`, `ρ_r0 = 1`, `k = 0`, `Λ = 0`) the code reproduces `a_b = 0.2`, `t_b = 0.1850973096622` and `ä(b) = 1047.1975512`, matching the known reference values `(0.2, 0.1850973096640289, 1047.197551173408)` within `2e-12` (dimensionless time) and `2.3e-8` (acceleration, relative `2.2e-11`). This coincidence is specific to the baseline convention and these benchmark parameters; it is not evidence that `a_b = 0.2` in general.

## 4. Curvature invariants and regularity

At the flat radiation bounce `H = 0`, `k = 0`, torsion is eliminated; the effective FLRW curvature invariants are finite: `R = −2κq_b`, `Ric² = K = 12(ä/a)²`, `Weyl² = 0`. Since `a_b > 0` and `ä(b) > 0` finite, the effective homogeneous ODE has a regular turning point. This is **regularity within the homogeneous effective model only**; it is not a proof of a regular inhomogeneous Riemann–Cartan spacetime, where torsion, shear, vorticity and constraint propagation must be solved.

## 5. Dirac spinor branch (no bounce numbers claimed)

Poplawski 2012 Eq. (10) and Cubero–Popławski 2020 give a different matter action/thermodynamics: `q_D = α_D n² = (9κ/16) n² ∝ a⁻⁶`, with `ρ_eff = ρ − q_D` and `p_eff = p + q_D` (opposite sign for pressure). With raw radiation scaling `ρ ∝ a⁻⁴`, `p = ρ/3`, the continuity residual is

```text
d(ρ_eff)/dt + 3H(ρ_eff + p_eff) = 6 H q_D ≠ 0
```

(symbolically verified: `27 κ n0² ȧ / (8 a⁷) = 6H q_D`). Therefore the raw radiation solution is **not** continuous; the Cubero–Popławski temperature/first-law closure is required. No bounce table is claimed for the Dirac branch in this pass; it is listed only to show why it is a separate convention. Its `α_D` is 18× the spin-fluid baseline and does not share the `p_eff = p − q` sign.

## 6. What is established and what is not

**Established within scope (Class B, effective homogeneous fluid truncation):**

- Exact symbolic `ρ_eff, p_eff, q`, modified Friedmann and acceleration equations; exact effective continuity; small-`a` rejection of a singular start for `α > 0`.
- Turning-point bounce condition `4q > ρ + 3p` (`Λ = 0`); flat radiation solution `a_b = sqrt(q0/ρ_r0)`, `q_b = ρ_b`.
- Four convention-specific regular homogeneous bounce solutions with finite curvature invariants, preserved constraints, and NEC/SEC/WEC/DEC violation at the bounce; quantitative comparison and normalization sensitivity.
- Baseline reference `(a_b, t_b, ä_b)` reproduced from parameters without assuming `a_b = 0.2`.

**Not established (C/D, remains open):**

- Whether the effective homogeneous fluid is dynamically admissible in a complete torsionful Einstein–Cartan initial-value problem; full constraint propagation, strong hyperbolicity, inhomogeneous stability.
- First-principles derivation of the micro-average factor (1/8 vs 1/4 vs 3/4); the 1/8 value is a convention (Class D).
- Significance of energy-condition violation for singularity theorems beyond the effective fluid model.
- Any black-hole interior, baby-universe, horizon or junction-condition claim; those remain UNRESOLVED.
