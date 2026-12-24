# Theoretical gaps assessment (2026-12-25)

All computational evidence is in `validation/theoretical_gap_checks.json`
(script `scripts/theoretical_gap_checks.py`) and `validation/independent_target_checks.json`.
A symbolic or numerical pass is not treated as physical validation; each item
states exactly what is established, under which assumptions, and what remains.

| Gap | Topic | Status |
| --- | --- | --- |
| 1 | Full Weyssenhoff constitutive closure | PARTIAL |
| 2 | Spin transport and derivative-stress closure | PARTIAL |
| 3 | Strong hyperbolicity | PARTIAL (homogeneous sector only; full PDE C) |
| 4 | Full Noether identities | PARTIAL (flat-space structural identity; project action open) |
| 5 | Canonical-to-metric energy-momentum correspondence | PARTIAL (flat space verified; torsionful C) |
| 6 | Belinfante-Rosenfeld reconstruction | PARTIAL (flat space verified; torsionful C) |
| 7 | Exact source spin normalization | PARTIAL (chain closes under stated identifications; source-variable equivalence C) |
| 8 | Conservation correspondence | PARTIAL (exact obstruction formula derived) |
| 9 | Torsionful applicability | PARTIAL (commutator term verified; torsion cannot rescue 49S) |
| 10 | Consistency with Einstein-Cartan field equations | PARTIAL (effective homogeneous system consistent; first-principles torsion derivation C) |
| 11 | Homogeneous and isotropic cosmological solutions | PARTIAL (exact constraint/acceleration; bounce family verified numerically) |
| 12 | Conditions for a regular cosmological bounce | PARTIAL (condition `4q > rho+3p` at `H=0`; reference bounce reproduced) |
| 13 | Viability of black-hole interior cosmologies | UNRESOLVED (conditions listed; no viable solution or matching) |

## Gap 1 - Full Weyssenhoff constitutive closure

**Setup:** Frenkel condition `S^{mu nu} u_nu = 0`; rest frame `S^{0i} = 0`,
spatial `S^{ij}` antisymmetric with 3 independent components. Dual spin vector
`s^mu = (1/2) eps^{mu nu rho sigma} u_nu S_{rho sigma}` (`s.u = 0`). In the
rest frame `S^{ij} = eps^{ijk} s_k`.

**Derived/checked (sympy):**
- `S^{ij}` is antisymmetric; `(1/2) S_{ij} S^{ij} = s.s` exactly.
- With the project `S_{ij} = (a^2/2) sigma_{ij}` and `S^{ij} = sigma^{ij}/(2a^2)`,
  `S^2 = (1/2) S_{mu nu}S^{mu nu} = sigma^2/8` (Definition A).
- Coefficient chain: `q = kappa s^2/4` and the source convention
  `s^2 = (hbar c n_f)^2/8` give `q = alpha n_f^2` with
  `alpha = kappa (hbar c)^2 / 32` exactly.

**Honest caveat (new observation):** the source convention
`s^2 = (hbar c n_f)^2/8` is a factor 1/2 below the naive isotropic spin-1/2
value `(hbar c n_f)^2/4` (spin vector magnitude `hbar/2` per particle). The
factor is a random-spin averaging/source convention, not derived from a
microscopic action here. Also, the full constitutive dynamics (evolution of
spin density beyond `n_f ~ a^-3`, equation of state/spin magnitude) is not
closed.

**Status:** PARTIAL. Closure is algebraically consistent once the random-spin
convention `s^2 = (hbar c n_f)^2/8` and the dual spin-vector identification
are assumed; first-principles derivation of the 1/8 convention remains C.

## Gap 2 - Spin transport and derivative-stress closure

- Second derivatives of the Frenkel condition produce the 30 constraints; the
  symmetric H-sector has 30 free components (see H-sector section below).
- The homogeneous effective continuity equation
  `d(rho_eff)/dt + 3H(rho_eff + p_eff) = 0` is **identically zero** for
  `rho_eff = rho_tot - q`, `p_eff = p_tot - q`, `q = alpha n0^2 a^-6`
  (verified symbolically for arbitrary `rho_m0, rho_r0, rho_vac, alpha, n0`).
- The full derivative-stress closure requires the lower-order source tensor
  `b_(mu alpha)beta`, which is not derived; the full spin-current divergence
  also remains incomplete beyond the obstruction formula in Gap 8.

**Status:** PARTIAL (homogeneous closure exact; general derivative stress C).

## Gap 3 - Strong hyperbolicity

- The homogeneous FLRW background can be written as the regular first-order
  system `da/dt = a H`, `dH/dt = -kappa(rho_eff+p_eff)/2 + k/a^2` (Lambda term
  cancels in the difference). The Friedmann constraint
  `C = H^2 - [kappa rho_eff/3 - k/a^2 + Lambda/3]` is **identically preserved**
  (`dC/dt = 0`) using continuity, and the Raychaudhuri combination
  `Hdot + H^2` equals `-kappa(rho_eff+3p_eff)/6 + Lambda/3` exactly.
- Therefore the homogeneous background ODE is regular across a turning point
  `H = 0` (no division by H); a bounce is an ordinary smooth solution of this
  2D system.
- This does **not** establish strong hyperbolicity of the full inhomogeneous
  Einstein-Cartan PDE system: the principal symbol including torsion and spin
  constraints, constraint propagation, gauge fixing and symmetrizer remain
  unresolved (C).

**Status:** PARTIAL (homogeneous sector regular; full PDE C).

## Gaps 4-6 - Noether identities, canonical-to-metric bridge, Belinfante-Rosenfeld

Flat-space structural verification (symbolic, 4D):
- Take a totally antisymmetric spin current
  `S^{lambda mu nu} = eps^{lambda mu nu rho} V_rho` (arbitrary functions `V_rho`).
- Verified identity `partial_mu partial_lambda S^{lambda mu nu} = 0` for all `nu`.
- With the local-Lorentz identity `T_can^{[mu nu]} = -(1/2) partial_lambda S^{lambda mu nu}`
  (derived from `partial_mu M^{mu rho sigma} = 0` with
  `M = x^rho T_can^{mu sigma} - x^sigma T_can^{mu rho} + S^{mu rho sigma}`),
  the Belinfante-Rosenfeld improved tensor
  `T_B^{mu nu} = T_can^{mu nu} + (1/2) partial_lambda S^{lambda mu nu}`
  is **symmetric** and its divergence equals the canonical divergence
  (verified symbolically on random symmetric parts plus explicit function
  `V_rho`).

**Limitations:** this is a flat-space structural check with the stated
convention. The project has no single specified matter action; a full curved,
torsionful Einstein-Cartan Noether identity, the torsion contribution to the
canonical-to-metric bridge and the exact Belinfante-Rosenfeld reconstruction in
EC remain C.

**Status:** PARTIAL (flat-space structural identity verified; torsionful/project-level open).

## Gap 7 - Exact source spin normalization

Under the identifications `S^{mu nu} = eps^{mu nu rho sigma} u_rho s_sigma`,
`S^2 = (1/2) S_{mu nu}S^{mu nu} = s^2`, Definition A `sigma^2 = sigma_ij sigma^ij`
and the source convention `s^2 = (hbar c n_f)^2/8`, the chain closes:

```text
S^2 = sigma^2/8 = (hbar c n_f)^2/8  =>  sigma^2 = (hbar c n_f)^2
q = kappa s^2/4 = kappa (hbar c n_f)^2/32 = alpha n_f^2
```

Checked symbolically (`q_equals_alpha_n2`, `sigma_sq_equals_hbarc_n_squared_if_S2_equals_s2`).
Source-variable identification (OK 1987 `mu^{ij}`, PBO/BHL spin variables,
density weights, OK Eq. (3.31) dotted index) remains C; no non-OCR source
inspection was possible in this pass.

**Status:** PARTIAL.

## Gap 8 - Conservation correspondence (exact obstruction)

Combining the local Weyssenhoff transport
`D_u S^{mu nu} = 2 u^{[mu} S^{nu]rho} a_rho` (valid when `D_u sigma = [omega, sigma]`)
with the volume term from `nabla_lambda u^lambda = theta` gives

```text
D_u S^{mu nu} = 2 u^{[mu} S^{nu]rho} a_rho - theta S^{mu nu}
nabla_lambda (u^lambda S^{mu nu}) = 2 u^{[mu} S^{nu]rho} a_rho
```

- In FLRW comoving flow (`a = 0`, `theta = 3H`), the divergence vanishes
  identically and `D_u S^{mu nu} = -3H S^{mu nu}`; for the lower-index branch
  `S_ij = C/a` this reproduces `dot S_ij + H S_ij = 0` and the scalings
  `S_ij ~ a^-1`, `S^ij ~ a^-5`, `S^2 ~ a^-6`, `sigma_ij = 2S_ij/a^2 ~ a^-3`
  (all symbolically checked).
- For accelerated flow the spin current is **not** conserved:
  `nabla_lambda(u^lambda S^{mu nu}) = 2 u^{[mu} S^{nu]rho} a_rho != 0`
  in general.

This identifies precisely why homogeneous FLRW conservation works and where it
fails generally. Complete conservation correspondence including material spin
derivative stress remains C.

**Status:** PARTIAL.

## Gaps 9-10 - Torsionful applicability and consistency with Einstein-Cartan field equations

- The Riemann-Cartan curvature commutator with arbitrary connection includes the
  torsion term `-T^lambda_{mu alpha} Q_{lambda nu beta}`; the torsion-free
  identities (49U/49V) do not transfer automatically. Verified generically in
  prior remediation `MATH-06` and re-checked for generic connections in
  `T-49S` (curvature antisymmetry in `(mu,alpha)` holds for any connection,
  torsion included).
- The homogeneous effective EC system
  `H^2 = kappa rho_eff/3 - k/a^2 + Lambda/3`,
  `a_ddot/a = -kappa(rho_eff+3p_eff)/6 + Lambda/3`, with
  `rho_eff = rho_tot - alpha n0^2 a^-6`, `p_eff = p_tot - alpha n0^2 a^-6`
  is internally consistent: continuity exact, acceleration equation follows
  from the Friedmann constraint (symbolically verified).
- A first-principles derivation of the coefficient `q = kappa s^2/4` from the
  full torsion field equations and a complete torsionful EC action/field system
  is not derived here; it remains conditional on the source convention.

**Status:** PARTIAL.

## Gaps 11-12 - Homogeneous/isotropic solutions and regular bounce conditions

**Exact formulas** (verified symbolically, `validation/theoretical_gap_checks.json`):

```text
H^2 = kappa/3 * (rho_m0 a^-3 + rho_r0 a^-4 + rho_vac - alpha n0^2 a^-6) - k/a^2 + Lambda/3
a_ddot/a = -kappa/6 * [rho_tot - alpha n0^2 a^-6 + 3(p_tot - alpha n0^2 a^-6)] + Lambda/3
         = -kappa/6 * (rho_tot + 3 p_tot - 4 q) + Lambda/3
```

- Small-`a` asymptotics: `lim_{a->0} a^6 H^2 = -alpha kappa n0^2 / 3 < 0`
  for positive spin density. Thus `H^2` is negative at sufficiently small `a`
  (for any `k`), while for large `a` it is positive for ordinary matter/radiation
  with `k` not too large: a turning point exists.
- Regular bounce condition at a turning point `H=0`:
  `a_ddot/a > 0` <=> `4q > rho_tot + 3 p_tot` when `Lambda=0`. For a
  radiation-only `k=0, Lambda=0` model, `H^2=0` gives `a_b^2 = q0/rho_r0`
  and `a_ddot/a = kappa rho_b/6 > 0`.
- **Numerical reproduction** (parameters `kappa=8*pi`, `alpha=kappa/32`,
  `q0=alpha n0^2=0.04`, `rho_r0=1`, `k=0`, `Lambda=0`):
  - `a_bounce = 0.1999999999999667` (analytic 0.2)
  - `t_bounce (quadrature) = 0.18509730966224558`,
    `t_bounce (ODE solve_ivp) = 0.1850973096622496`
  - `a_ddot(bounce) = 1047.197551197818`
  - matches the known reference values `(0.2, 0.1850973096640289, 1047.197551173408)`
    within tolerance.
- **Randomized admissible parameter tests:** 19 turning points found for random
  `rho_m0, rho_r0, rho_vac, q0, k in {-1,0,+1}`; 19/19 satisfy
  `a_ddot/a > 0` at the root (bounce condition). See JSON for samples.

**Limitations:** this establishes bounce conditions inside the homogeneous
effective Einstein-Cartan fluid model (classification B under its stated
assumptions), not a full inhomogeneous EC bounce. Whether the effective fluid
is dynamically admissible in a PDE setting remains C.

**Status:** PARTIAL (homogeneous effective model resolved and numerically verified).

## Gap 13 - Viability of black-hole interior cosmologies

- Necessary conditions for a homogeneous closed (`k=+1`) interior bounce:
  `H^2=0` gives `kappa(rho_tot - q)/3 = 1/a^2`, requiring `rho_tot > q`; the
  bounce acceleration condition remains `4q > rho_tot + 3p_tot` (Lambda=0).
  For dust: `rho/4 < q < rho`; for radiation: `rho/2 < q < rho`.
- Obstructions to physical viability:
  1. Inhomogeneous Einstein-Cartan collapse evolution is not solved; the
     repository's Phase 6/7/8 gate is NO-GO/blocked for the general Weyssenhoff
     system and the GUI/reduced model exits its domain at the scale-factor floor
     (no horizon crossing).
  2. Matching an interior to a Schwarzschild exterior across a timelike
     boundary requires Israel-Darmois junction conditions; non-vacuum interior
     pressure requires a surface stress layer, and complete Riemann-Cartan
     (torsion) junction conditions are not derived.
  3. Trapped-surface/event-horizon formation requires a dynamic solution and
     apparent/event horizon analysis; none exists here.
  4. Full causal propagation (principal symbol/strong hyperbolicity) is not
     established.
- **Verdict:** no physically viable black-hole interior cosmology or baby
  universe is demonstrated; the homogeneous bounce is a mathematical toy
  interior specialization, not evidence for a black-hole universe.

**Status:** UNRESOLVED.

## Summary of theoretical progress in this pass

Resolved or made explicit within stated scope:
- full transport relation including the volume term and exact conservation
  obstruction (Gap 8);
- homogeneous background regularity/constraint preservation across `H=0` (Gap 3,
  homogeneous part);
- explicit bounce condition and numerical reproduction of the reference bounce
  (Gaps 11-12);
- flat-space Belinfante improvement identity (Gaps 4-6, flat part);
- normalization coefficient chain and factor-2 convention observation (Gaps 1, 7).

Still unresolved (C): first-principles random-spin `1/8` convention; full
derivative-stress closure; full curved torsionful Noether/energy-momentum
identity and Belinfante reconstruction; strong hyperbolicity of the full PDE;
exact source-variable normalization and OK 1987 Eq. (3.31) dotted index;
first-principles torsion derivation of `q = kappa s^2/4`; inhomogeneous
collapse/bounce; black-hole interior viability and junction conditions.
