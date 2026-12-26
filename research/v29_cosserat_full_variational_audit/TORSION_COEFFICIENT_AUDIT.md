# Torsion coefficient audit (C16)

## 1. Question

Does the material-frame kinetic term
```text
S_kin = ∫√-g [ (1/2) S^{ij} Ω_ij - H_spin(S,n) ] d^4x
```
already contain the Weyssenhoff torsion coupling, and how does it compare with the independent U-05a interaction
```text
L_Σ = α Σ^{μν} u^λ K_{μλν} ,       Σ^{μν}=e_i^μ e_j^ν S^{ij} ?
```

## 2. Exact covariant identity

Write `Ω^K_ij = e_{iμ} u^ν e_j^ρ K^μ{}_{νρ}`. Using `K^μ{}_{νρ}=g^{μσ}K_{σνρ}` and the triad completeness/contraction,
```text
S^{ij} Ω^K_ij
  = S^{ij} e_{iμ} u^ν e_j^ρ g^{μσ} K_{σνρ}
  = S^{ij} e_i^σ e_j^ρ u^ν K_{σνρ}
  = Σ^{σρ} u^ν K_{σνρ}
  = Σ^{μν} u^λ K_{μλν}       (renaming σ→μ, ρ→ν, ν→λ).
```
No integration by parts and no constant-torsion assumption is used in this identity. The numerical check (`scripts/torsion_double_counting.py`) evaluates it in the rest frame and two boosted frames with a random contortion:
```text
max |S^{ij}Ω^K_ij − Σ^{μν}u^λK_{μλν}| = 3.55e-15 .
```

Consequently
```text
(1/2) S^{ij}Ω^K_ij = (1/2) Σ^{μν}u^λK_{μλν} .
```
The kinetic term supplies exactly the U-05a channel with coefficient `1/2` — the coefficient that U-05a fixed by matching the minimal Einstein–Cartan spin-fluid normalization `q_min = (κ_project/4)s²`.

## 3. Explicit coefficient comparison

Use the U-05a 24-component basis `x` of torsion components, with symmetric quadratic matrices `M_R`, `M_E` and operator `A(β)=-M_R+(1/(2β))M_E`. Let `b_S` be the U-05a source vector for `L_Σ(α=1)=Σ^{ij}K_{i0j}`. Then:

| Action content | Coefficient of `S^{ij}Ω^K_ij` (`β_src`) | Torsion source vector | Torsion solution `T=-(κ16 β_src/2)A^{-1}b_S` | Effective spin quartic coefficient (relative to U-05a `α=1/2`) |
| --- | ---: | --- | --- | ---: |
| Kinetic term only (`α=0`) | `1/2` | `(1/2)b_S` | `T_U` | `1` |
| U-05a `L_Σ` only (`α=1/2`, no kinetic torsion part) | `1/2` | `(1/2)b_S` | `T_U` | `1` |
| v28 both kinetic and `L_Σ(α=1/2)` | `1` | `b_S` | `2 T_U` | `4` |
| General `α` with kinetic term | `α+1/2` | `(α+1/2)b_S` | `(1+2α)T_U` | `(1+2α)²` |

Here `T_U ≡ -(κ16/4)A(β)^{-1}b_S` is the U-05a `α_Sigma=1/2` solution. The factors are independent of `β` and of the cancellation of the Workstream-B contortion correction. Independent numerical checks:
- `torsion_double_counting.py`: for every tested `β`, `||T_{v28}||/||T_{kinetic-only}|| = 2.000000000`, and the torsion-eliminated spin coefficient ratio is `4.000000000`.
- `cartan_holst_variation.py`: independent connection variation of `(1/2)SΩ^K` equals `(1/2)b_cov·δx` to `4.44e-16`; torsion ratio `2.0`, effective spin ratio `4.0` over all tested `β`.

The `β` dependence of `T_U` and of the effective quartic term is the U-05a result: the eliminated spin term is proportional to `θ(β)=β²/(1+β²)`. Thus the double-counting factor `4` multiplies the entire `θ`-suppressed minimal-EC contribution; it is not absorbed by the Holst term.

## 4. Answers to the four C16 alternatives

1. **Does the additional coupling duplicate the existing kinetic interaction?**  
   **YES for the torsion-source channel.** `L_Σ` and the contortion part of `(1/2)SΩ` are algebraically proportional to the same `Σ^{μν}u^λK_{μλν}` contraction. There is no new independent tensor structure in this minimal model.

2. **Does it change the coefficient?**  
   **YES if both are retained with nonvanishing `α`.** Total source coefficient is `α+1/2`; the torsion field doubles for `α=1/2`, and the eliminated spin quadratic term is multiplied by four.

3. **Does it introduce an independent interaction?**  
   **NO** in the present action: it is the same source channel (a rescaling of the Weyssenhoff coupling). It does not create a new derivative coupling or independent spin current. If one wants a genuinely independent coupling, it would have to involve a different irreducible torsion/spin projection or derivatives, which is outside the v28 ansatz.

4. **Does it violate the established U-05a normalization?**  
   **YES as written with `α=1/2` plus the kinetic term.** U-05a fixed `α_Sigma=1/2` for the *total* source. The kinetic term alone already saturates that normalization. With `α=1/2` added, the effective minimal-EC spin coefficient is `4q_min` rather than `q_min` at the same `S`. Non-double-counted coexistence requires `α=0` (omit independent `L_Σ`) or an explicit renormalization keeping `β_src=1/2`.

## 5. β limits and conventions

- `β→∞` (`θ→1`): minimal Einstein–Cartan limit; `T_U` finite; all ratios above unchanged.
- `β→0`: `A(β)` remains full-rank for every `β≠0` tested, dominated by `(1/(2β))M_E`; for the physical Weyssenhoff channel `b_S^T M_E^{-1}b_S=0`, so the torsion norm scales as `|β|^1` and the effective spin coefficient as `β²`. The Holst coefficient `1/(2β)` and the Nieh–Yan boundary coefficient diverge; `β=0` is a singular parameter limit, not a finite action point. See `CARTAN_HOLST_VARIATION.md`.
- `β→-β`: the Holst sign flips; for this physical channel the eliminated effective spin coefficient is even in `β` to numerical precision. Generic sources with nonzero `b^T M_E^{-1}b` need not be even; no general parity theorem is claimed.
- Index orientation: `Σ^{μν}u^λK_{μλν}` is the covariant promotion whose rest-frame `u=(1,0,0,0)`, `Σ^{0i}=0` component is `Σ^{ij}K_{i0j}`, matching U-05a. The swapped `K_{ij0}` channel remains the null control channel from U-05a.

## 6. Limitations and status

- **Assumptions:** fixed metric, metric-compatible torsion, algebraic torsion elimination with the U-05a constant-torsion operator; no torsion derivatives or propagating torsion.
- **Methods:** exact tensor identity + component checks in rest/boosted frames; U-05a 24×24 operator comparison; independent connection variation.
- **Not covered:** nonlinear torsion derivatives, boundary/junction terms, a Dirac spinor source (its source is a different axial-current channel and would add a separate term), or a first-principles derivation of `S^{μν}` from microphysics.
- **Classification:** C16 covariant identity and coefficient comparison **SYMBOLICALLY VERIFIED + NUMERICALLY VERIFIED**; the v28 assumption that the RC kinetic term and U-05a interaction coexist without double-counting is **REJECTED as written** and **CONDITIONAL** only after `α=0` (or equivalent renormalization).

Evidence: `validation/TORSION_DOUBLE_COUNTING.json`, `validation/CARTAN_HOLST_VARIATION.json`, `scripts/torsion_double_counting.py`, `scripts/cartan_holst_variation.py`.
