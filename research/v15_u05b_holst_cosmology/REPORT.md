# U-05b report — cosmological consequences of Holst/Barbero–Immirzi torsion suppression

**Status:** additive continuation of U-05a on branch `research/v15-u05b-holst-cosmology-2026-12-25`.  
**Decision:** **B — established within the effective homogeneous spin-fluid models M1–M4 and the Poplawski-type Dirac source model.**  
**Programme status:** U-05 remains PARTIAL/NOT_RESOLVED overall; U-05a established `theta(beta)=beta^2/(1+beta^2)`, and this report propagates that dependence through the project's bounce calculations.

## 1. Input from U-05a

In `research/v14_u05_holst_torsion_elimination/` the independent 24-component torsion-elimination calculation gave

```text
L_eff = kappa16 theta(beta) [ (alpha_Sigma^2/4) Sigma_{mu nu}Sigma^{mu nu}
                               - alpha_Sigma eta eps^{mu nu rho sigma}J_mu Sigma_{nu rho}U_sigma
                               + 6 eta^2 J_mu J^mu ] + torsion-independent terms,
theta(beta) = beta^2/(1+beta^2),   kappa16 = 2 kappa_project.
```

For the project's normalization `alpha_Sigma = 1/2`, `s^2 = (1/2) Sigma_{mu nu}Sigma^{mu nu}` and baseline `alpha0 = kappa (hbar c)^2/32`:

```text
q(beta) = theta(beta) q_min,
alpha(beta) = theta(beta) alpha0.
```

The minimal-EC baseline is `theta=1` (`beta -> infinity`). This report asks how the finite-`beta` suppression changes the spin-fluid models M1–M4 and the Dirac branch.

## 2. Spin-fluid models M1–M4

The benchmark is the same flat radiation-dominated, `k=0`, `Lambda=0` model as v12.1:

```text
rho = rho_r0 a^-4,  p = rho/3,  n_f = n0 a^-3,  q(beta) = theta q0_min a^-6,
kappa = 8 pi G,  rho_r0 = 1,  a0 = 1,
n0^2 = 0.04 / (kappa/32),  q0_min = c kappa n0^2,
c = {1/32, 1/16, 1/8, 3/16} for M1..M4.
```

At the turning point `H=0`, `rho=q` gives the exact scaling

```text
a_b(beta) = sqrt(theta) a_b(infinity),
rho_b(beta) = rho_r0 a_b^-4 = theta^-2 rho_b(infinity),
q_b(beta) = rho_b(beta),
B(beta) = a_ddot/a = kappa rho_b/3 = theta^-2 B(infinity),
a_ddot(beta) = B a_b = theta^-3/2 a_ddot(infinity),
Ricci = -6 B = theta^-2 Ricci(infinity),
Ricci^2 and Kretschmann = 12 B^2 = theta^-4 (minimal values),
NEC_b = -2 rho_b/3 = theta^-2 NEC_b(infinity),
SEC_b = -2 rho_b = theta^-2 SEC_b(infinity).
```

The bounce condition `4q > rho+3p` at `H=0` is equivalent to `4 rho_b > 2 rho_b` (true for every `theta>0`), and the energy-condition pattern is unchanged: `rho_eff=0`, `p_eff=-2rho_b/3`, so NEC, SEC, WEC and DEC all fail at the bounce for every finite nonzero `beta`.

### 2.1 Bounce scale factor `a_b`

| Model | `beta=0.5` (`theta=0.2`) | `beta=1` (`0.5`) | `beta=2` (`0.8`) | `beta=10` (`0.9901`) | `beta=infinity` (`1`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| M1 (1/32) | 0.089443 | 0.141421 | 0.178885 | 0.199007 | 0.200000 |
| M2 (1/16) | 0.126491 | 0.200000 | 0.252982 | 0.281439 | 0.282843 |
| M3 (1/8) | 0.178885 | 0.282843 | 0.357771 | 0.398015 | 0.400000 |
| M4 (3/16) | 0.219089 | 0.346410 | 0.438178 | 0.487467 | 0.489898 |

### 2.2 Bounce time `t_b` from `a_b` to `a=1`

The quadrature has a closed form. With `a=a_b x`:

```text
H^2 = (kappa/3) a_b^-4 x^-6 (x^2-1),
t_b = integral_{a_b}^{1} da/(a H)
    = sqrt(3/kappa) a_b^2 F(1/a_b),
F(X) = integral_1^X x^2/sqrt(x^2-1) dx
     = 1/2 [ X sqrt(X^2-1) + arcosh X ].
```

| Model | `beta=0.5` | `beta=1` | `beta=2` | `beta=10` | `beta=infinity` |
| --- | ---: | ---: | ---: | ---: | ---: |
| M1 | 0.176346 | 0.180146 | 0.183261 | 0.185010 | 0.185097 |
| M2 | 0.178979 | 0.185097 | 0.189805 | 0.192317 | 0.192440 |
| M3 | 0.183261 | 0.192440 | 0.198623 | 0.201500 | 0.201631 |
| M4 | 0.186786 | 0.197744 | 0.203917 | 0.206091 | 0.206171 |

As `theta -> 0`, `a_b -> 0` while `t_b -> 0.5 sqrt(3/kappa) = 0.172747...`, the flat-radiation big-bang time from `a=0` to `a=1`; the finite-`a` bounce disappears. At `theta=1` these numbers reproduce v12.1 M1–M4 to better than `1e-10`.

## 3. Dirac branch

From v12.2, the source-model closure is

```text
rho = h_* T^4,  p = rho/3,  n = h_n T^3,
rho_eff = rho - alpha_D n^2,  p_eff = p + alpha_D n^2,
alpha_D = theta alpha_D0,  alpha_D0 = 9 kappa/16.
```

Continuity is identically satisfied by

```text
a(T) = (A/T) exp(3 alpha_D h_n^2 T^2/(4 h_*)),  A = a_r T_r.
```

The critical point and cusp velocity are

```text
T_cr = sqrt(2 h_*/(3 alpha_D h_n^2)) = T_cr(infinity)/sqrt(theta),
T_st = sqrt(h_*/(alpha_D h_n^2)) = T_st(infinity)/sqrt(theta),
a_cr = A sqrt(3 e alpha_D h_n^2/(2 h_*)) = sqrt(theta) a_cr(infinity),
v^2 = (2 kappa e/(27 alpha_D)) (h_*/h_n)^2 A^2 = v^2(infinity)/theta,
T_cr a_cr/A = sqrt(e) (invariant),
T_cr/T_st = sqrt(2/3) (invariant).
```

The symbolic check confirms `v^2` for `alpha_D = 9 kappa/16` reduces to Poplawski's Eq. (24), `v^2 = (32e/243)(h_*/h_n)^2 A^2`; with finite `theta` the same formula carries `1/theta`.

### 3.1 Numerical example (Planck units, `kappa=1`, `A=1`, `g_b=28`, `g_f=90`)

| `beta` | `theta` | `T_cr` | `a_cr/A` | `v/A` | `rho_eff(T_cr)` | `p_eff/rho_eff` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.5 | 0.2 | 1.754778 | 0.939561 | 5.715068 | 110.997728 | 3 |
| 1 | 0.5 | 1.109819 | 1.485576 | 3.614526 | 17.759636 | 3 |
| 2 | 0.8 | 0.877389 | 1.879122 | 2.857534 | 6.937358 | 3 |
| 10 | 0.9901 | 0.788675 | 2.090496 | 2.568604 | 4.529151 | 3 |
| infinity | 1 | 0.784761 | 2.100922 | 2.555856 | 4.439909 | 3 |

At `theta=1` this matches v12.2 (`T_cr=0.7847606893`, `a_cr/A=2.1009223490`, `v/A=2.5558561876`). For every `theta>0`: `rho_eff(T_cr)>0`, NEC, SEC and WEC hold, DEC fails because `p_eff/rho_eff=3`, and the bounce remains a cusp (`a-a_cr ~ v|t-t_b|`, `v ~ theta^-1/2`, curvature distributional). As `theta -> 0`, `alpha_D -> 0`, `T_cr -> infinity`, `a_cr -> 0`, `v -> infinity`: the cusp bounce tends to the singular hot-big-bang limit; no smooth regular bounce is created or removed by finite `beta`.

## 4. Interpretation

1. The minimal-EC values published in v12.1/v12.2 correspond to `theta=1` (`beta -> infinity`). Finite Barbero–Immirzi `beta` universally suppresses the torsion-eliminated source terms, so the spin-fluid bounce moves to smaller `a_b` (by `sqrt(theta)`) and much larger density/curvature (by `theta^-2`/`theta^-4` for invariants).
2. The bounce time `t_b` is less sensitive than `a_b` because the upper integration scale changes; it approaches the flat-radiation big-bang time `0.5 sqrt(3/kappa)` as `theta -> 0`, while the bounce scale vanishes.
3. In the Dirac branch, finite `beta` increases `T_cr`, `v` and the distributional cusp coefficient, and decreases `a_cr` and `T_st`, without changing the `p/rho=3` DEC violation or the cusp nature. The invariant `T_cr a_cr/A=sqrt(e)` is independent of `beta` and of `alpha_D`.
4. The model baseline `alpha0` is therefore a `beta -> infinity` (minimal-EC) choice. If the theory contains a finite Holst term, all cosmological spin-correction predictions must be quoted as functions of `beta`; this adds a new phenomenological parameter unless `beta` is fixed by a separate principle or observation.

## 5. What remains open

- `beta` is not derived or measured; no numerical value is claimed.
- The spin-fluid models M1–M4 are effective homogeneous fluid truncations; they are not complete torsionful Einstein–Cartan solutions.
- The Dirac branch remains a source-model thermodynamic closure with a distributional cusp, not a smooth regular bounce.
- The project's spin micro-average (`1/8` vs `1/4` vs `3/4`) is separate from `theta` and remains a convention; note that e.g. M2 at `theta=0.5` has the same effective `q0` as M1 at `theta=1`, illustrating the parameter degeneracy between micro-average and `beta`.
- No inhomogeneous perturbations, stability, horizons, junction conditions or black-hole-interior claim; U-06/U-07/U-08 remain open.

## 6. Reproduce and verification

```text
python -B -X utf8 research/v15_u05b_holst_cosmology/scripts/holst_cosmology_scaling.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v15_u05b_holst_cosmology/tests
```

The script writes `validation/HOLST_COSMOLOGY_RESULTS.json`; tests currently pass 30/30. All quantities and checks are recorded in that JSON.
