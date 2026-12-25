# U-08a report — linear scalar perturbations of the effective spin-fluid bounce

**Status:** additive continuation on branch `research/v20-u08a-scalar-perturbations-2026-12-25` (from v19 commit `bb46f72`).  
**Decision:** **B/C — conditional linear scalar instability diagnostic for the effective homogeneous spin-fluid bounce; full inhomogeneous EC problem remains open.**  
**Programme status:** U-08 remains PARTIAL/NOT_RESOLVED overall.

## 1. Model and perturbations

The background is the flat radiation-dominated effective spin-fluid model used in U-05b:

```text
rho = rho0 a^-4,  p = rho/3,  n = n0 a^-3,
q(beta) = theta(beta) q_min = alpha(beta) n^2,  theta=beta^2/(1+beta^2),
a_b(beta)=sqrt(theta) a_b(infinity).
```

Set `x=a/a_b >= 1` and `u=q/rho = 1/x^2`. For adiabatic barotropic scalar perturbations with radiation relation `delta rho/rho = (4/3) delta n/n` and `delta q/q = 2 delta n/n`:

```text
delta q = (3/2) (q/rho) delta rho,
delta rho_eff = delta rho - delta q = delta rho [1 - (3/2)u],
delta p_eff = delta rho/3 - delta q = delta rho [1/3 - (3/2)u].
```

Therefore

```text
c_s^2 = delta p_eff / delta rho_eff
      = [1/3 - (3/2)u]/[1 - (3/2)u]
      = (4/9 - 2u)/(4/3 - 2u)
      = (2x^2 - 9)/[3(2x^2 - 3)],
```

which matches the Phase 11/14C reduced acoustic speed `c_s^2=[w(1+w)rho-2q]/[(1+w)rho-2q]` with `w=1/3`.

In conformal Newtonian gauge (`ds²=a²[-(1+2Φ)dη²+(1-2Φ)δ_ij dx^i dx^j]`, no anisotropic stress for a perfect fluid), the scalar potential satisfies

```text
Φ'' + 3 Hcal (1+c_s^2) Φ'
    + [2 Hcal' + (1+3c_s^2) Hcal^2 + c_s^2 k^2] Φ = 0,
```

where `Hcal=a'/a` and primes denote conformal time. The script validates this equation against the known radiation solution (`a∝η`, `c_s²=1/3`, `Φ∝(sin x - x cos x)/x³`) and matter solution (`a∝η²`, `c_s²=0`, `Φ=C1+C2/η⁵`), both symbolically exact.

## 2. Pathology across the bounce

| `x=a/a_b` | `u=q/rho` | `c_s²` | regime |
| ---: | ---: | ---: | --- |
| 1 | 1 | +7/3 ≈ 2.333 | **superluminal >1 at bounce** |
| 1.1 | 0.826 | +3.782 | superluminal |
| `√(3/2)≈1.2247` | 2/3 | ±∞ | **pole; potential equation singular** |
| 1.5 | 0.444 | -1.000 | **gradient instability `c_s²<0`** |
| 2.0 | 0.25 | -0.0667 | gradient instability |
| `√(9/2)≈2.1213` | 2/9 | 0 | zero-speed boundary |
| 2.5 | 0.16 | +0.1228 | subluminal `0<c_s²<1/3` |
| 3.0 | 0.111 | +0.200 | subluminal `0<c_s²<1/3` |
| 5.0 | 0.04 | +0.2908 | approaches 1/3 as `x→∞` |

Thus the effective model does **not** admit a healthy linear scalar evolution across the bounce:

- near/at the bounce, scalar acoustic perturbations are superluminal (`c_s²=7/3`);
- the potential equation has a singular `c_s²` pole at `x=√(3/2)`;
- between `x=√(3/2)` and `x=√(9/2)` the scalar gradient term has the wrong sign, yielding exponential growth of high-k modes;
- only after `a>√(9/2)a_b≈2.12 a_b` does `c_s²` return to the healthy subluminal interval.

The `c_s²` pole corresponds to `W=(1+w)rho-2q=0`, the same degeneracy noted in the Phase 11/14C acoustic block.

## 3. Holst/Immirzi dependence and WKB growth estimate

In terms of `x=a/a_b`, all dimensionless coefficients and pathology locations are independent of `θ(β)`. The Holst parameter only rescales `a_b(β)=√θ a_b(∞)`; a physical wavenumber enters through `K=k a_b`. Therefore finite `β` cannot remove the UV scalar instability: for any `θ>0`, sufficiently high-k modes satisfy `k a_b≫1`.

Using the conformal-time relation for the dimensionless background (`a_b=1`, `κ=1`),

```text
dη = sqrt(3) x dx / sqrt(x^2-1),
```

the WKB amplification exponent across the negative band is

```text
G(K) = K * sqrt(3) ∫_{√(3/2)}^{√(9/2)} x sqrt(-c_s²(x))/sqrt(x²-1) dx
     ≈ 2.38240544807 K.
```

Selected values:

| `K=k a_b` | `G(K)` | `exp G` (indicative) |
| ---: | ---: | ---: |
| 1 | 2.382 | ≈10.8 |
| 10 | 23.824 | ≈2.2×10¹⁰ |
| 100 | 238.241 | ≈2.9×10¹⁰³ |
| 1000 | 2382.405 | >10³⁰⁴ |

The exact mode equation is singular at the endpoint `x=√(3/2)` where `c_s²` diverges; the WKB integral is therefore an instability diagnostic and not a rigorous transfer matrix across the pole. The existence of the pole and negative-`c_s²` interval is already a structural failure of the reduced perturbation closure.

## 4. What this resolves and what remains open

**Established conditionally (B/C):**

- The adiabatic scalar perturbation speed of the effective spin-fluid model equals `(2x²-9)/[3(2x²-3)]`.
- The scalar potential equation is the standard Newtonian-gauge perfect-fluid equation and passes radiation and matter limit checks.
- The effective bounce possesses a superluminal region at the bounce, a singular speed pole, a negative-`c_s²` gradient-instability band, and only a limited healthy late-time region.
- Holst suppression only shifts the bounce scale; it does not remove these dimensionless pathologies.

**Still open / not claimed:**

- Full inhomogeneous Einstein–Cartan perturbation theory, spin-density/entropy/anisotropic perturbations, vector/tensor modes, and a consistent gauge-invariant constraint analysis.
- A UV completion or microphysical regularization of the `c_s²` pole / gradient instability; the effective model cannot be used across the bounce for arbitrary k without one.
- Horizon formation, black-hole interior, Riemann–Cartan junction conditions and baby-universe claims.
- No full solution or regular inhomogeneous bounce is constructed; the result reinforces the obstruction to treating the homogeneous effective bounce as a stable inhomogeneous cosmology.

## 5. Reproduce

```text
python -B -X utf8 research/v20_u08a_scalar_perturbations/scripts/scalar_perturbations_u08a.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v20_u08a_scalar_perturbations/tests
```
