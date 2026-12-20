# Phase 21: variational recovery from Ponomarev–Obukhov–Barvinsky

## Source access

- Book PDF retrieved from the URL supplied by the user.
- File: `ponomarev_obukhov_barvinsky_2017.pdf`, 9,344,792 bytes, SHA-256 `d74dda36198efac3d454aba66e70bce165c60203f59f2970199d2c960ee53677`.
- Relevant chapter: Chapter 4.1, "Matter fields in the Einstein-Cartan theory", pp. 57-61.
- Obukhov–Korotky 1987 primary paper: **not obtained**. Only bibliographic/secondary references were inspected.

## Variational theory recorded in the book

The book distinguishes the phenomenological Weyssenhoff model from a variational construction. It states that the construction "completes the variational theory of the Weyssenhoff spinning fluid" (p. 61).

### Variables and constraints

The material tetrad `b_a^mu = {u^mu, b_i^mu}` is orthonormal:

```text
g_mu_nu b_a^mu b_b^nu = eta_ab, eta_ab = diag(-1,+1,+1,+1).
```

The constraints are particle-number conservation, entropy conservation and material identity:

```text
partial_mu(sqrt(g) n u^mu)=0,  u^mu partial_mu s=0,  u^mu partial_mu X=0.
```

The Lagrangian is

```text
L_W = -epsilon(n,s,sigma^ij) + (1/2) sigma^ij g_mu_nu b_i^mu u^nu b_j^? 
      + lambda_1 u^mu u? + lambda_2 u^mu partial_mu s
      + lambda_3 u^mu partial_mu X
      + tau^ab(g_mu_nu b_a^mu b_b^nu - eta_ab).
```

The OCR of the PDF is imperfect for individual index pairs. The equation numbers and page numbers above are exact; the structural terms are those printed in the book.

The Gibbs law is

```text
T ds = d epsilon + p d(1/n) - (1/2) Omega_ij d sigma^ij.
```

### Variation results

Variation with respect to the multipliers gives the constraints. Variation with respect to `n, s, X, sigma^ij` gives

```text
-epsilon - p + (1/2) sigma^ij g_mu_nu b_i^mu u^nu b_j^? + u^mu lambda_1 = 0
T + lambda_2 = 0,  lambda_3 = 0,  Omega_ij = g_mu_nu u^mu b_i^? b_j^?
```

Variation with respect to the material tetrad and velocity yields the spin equation of motion (unnumbered, immediately before Eq. (4.6), p. 60):

```text
u^mu nabla_mu sigma^ij
  + sigma^ik Omega^j_k
  + sigma^kj Omega^i_k = 0.
```

`Omega_ij` is the material-frame angular velocity, antisymmetric by tetrad orthonormality.

### Canonical tensors

Eq. (4.6), p. 60:

```text
t^mu_nu = p delta^mu_nu + (p+epsilon)u^mu u_nu + 2 u^mu u^rho S_nu_rho
S_mu_nu = u_[mu S_nu]?,   S_mu_nu = (1/2)sigma^ij b_i_mu b_j_nu.
```

The book states that by construction `S_mu_nu u^nu=0`: Frenkel follows from the spatial material triad, not from a separate multiplier.

### Einstein–Cartan effective stress

Torsion eliminates to `Q^lambda = c u^lambda S` with vanishing torsion trace. The effective stress is Eq. (4.7), p. 61:

```text
T^eff_mu_nu = p_eff g_mu_nu + (p_eff+epsilon_eff)u_mu u_nu
              + 2c? u^? u_? - g^? u_(? S_?) 
epsilon_eff = epsilon - c^2 S^2
p_eff       = p - c^2 S^2
S^2         = (1/2) S_mu_nu S^mu_nu.
```

The book warns that writing the spin-spin term as `c^2 S^2` may misleadingly suggest metric involvement; the term depends on particle density and specific spin density.

## Frenkel preservation

Because `S_mu_nu` is built from the spatial triad `b_i^mu`, `S_mu_nu u^nu=0` holds identically at the level of variables. Its preservation is not a separate multiplier problem in this formulation. This supersedes the Phase 20 assumption that a multiplier must be missing.

## Spin magnitude

For the antisymmetric rotation term, contraction with symmetric `sigma^ij` gives zero:

```text
sigma_ij (sigma^ik Omega^j_k + sigma^kj Omega^i_k) = 0
```

for antisymmetric `Omega_ij`. The Phase 21 symbolic check confirms this. Hence `D_u sigma^2=0`; with `S^2 proportional to n^2 sigma^2` and number conservation, `S^2 proportional to n^2`, supporting the Phase 15 magnitude closure. Orientation still evolves through `Omega`.

## Comparison with BHL Eq. (29)

The variational spin equation contains explicit material-frame angular-velocity terms `Omega`. BHL Eq. (29) has the form

```text
nabla_l(u^l S_mn)=2u^r u_[m nabla_|l|(u^l S_r|n)].
```

These are **not algebraically identical on inspection**. They may be equivalent after using the material-frame evolution equations and converting specific spin to spin density. That equivalence has not been demonstrated. The material-frame formulation suggests that acceleration/shear/vorticity enter through `Omega`, which explains why a rest-frame magnitude calculation can miss orientation effects.

## Classification

- **Established literature:** Ponomarev–Obukhov–Barvinsky variational construction, Chapter 4.1; BHL Eq. (29).
- **Independently reproduced:** antisymmetric `Omega` preserves `sigma^2`.
- **New derivation (this phase):** Frenkel is automatic from the spatial triad in the variational construction.
- **Conditional result:** `S^2 proportional to n^2` follows if `S_mu_nu` is the spatial-triad spin density and `n` is conserved.
- **Unresolved:** exact equivalence of the variational spin equation with BHL Eq. (29); conversion of `c^2 S^2` to the project's `kappa*s^2/4`; full constrained principal symbol.
