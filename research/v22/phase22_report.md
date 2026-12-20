# Phase 22 report: material frame, spin density and BHL equivalence

## Sources

- Ponomarev, Obukhov and Barvinsky (2017), Chapter 4.1, pp. 57–61. Full PDF inspected; SHA-256 `d74dda36198efac3d454aba66e70bce165c60203f59f2970199d2c960ee53677`.
- BHL arXiv:0706.2367v2 Eq. (29).
- Obukhov–Korotky 1987 primary text: still unavailable.

## Material-frame connection

The material tetrad is `b_a^mu={u^mu,b_i^mu}` with

```text
g_mu_nu b_a^mu b_b^nu = eta_ab = diag(-1,+1,+1,+1).
```

Define the material angular velocity

```text
Omega_ij = b_i . D_u b_j.
```

Orthonormality gives `Omega_ij=-Omega_ji`. The boost part is the acceleration:

```text
Omega_0i = -A_i,
D_u b_i^mu = Omega_i^j b_j^mu - A_i u^mu.
```

The spatial `Omega_ij` encodes the rotation of the triad relative to the fluid and can include vorticity and shear. It is not zero merely because the frame is comoving.

## Spin tensor and density conversion

The book defines

```text
S_mu_nu = (1/2) sigma^ij b_i_mu b_j_nu,
S^2 = (1/2) S_mu_nu S^mu_nu,
```

and the specific spin invariant

```text
sigma^2 = (1/2) sigma^ij sigma_ij.
```

Using the spatial triad orthonormality, the symbolic check gives

```text
S^2 = (1/8) sigma^ij sigma_ij = sigma^2/4.
```

The factor is exactly `1/4`. This is a **notation/density conversion**, not a physical discrepancy: a squared spacetime spin density and a squared specific spin differ by the square of the spin-density normalization. It directly explains how an apparent factor of four can arise between BHL `S^2` and a project `s^2` if one is specific and the other is density-level.

## Frenkel condition

Frenkel follows identically from the spatial triad:

```text
S_mu_nu u^nu = 0.
```

No separate multiplier is needed. Preservation is structural as long as the orthonormality constraint is maintained by the multiplier equations. This contrasts with the BHL-only analysis, where preservation was conditional.

## Magnitude

The spin equation

```text
u^mu nabla_mu sigma^ij
  + sigma^ik Omega^j_k + sigma^kj Omega^i_k = 0
```

has an antisymmetric `Omega`. Contracting with `sigma_ij` gives zero, so `D_u sigma^2=0`. If `sigma^2` is the specific spin squared and `n` is conserved, then

```text
S^2 = sigma^2/4 proportional to n^2
```

for constant specific spin. This supports the Phase 15 magnitude closure under these definitions.

## BHL equivalence

Not proven. BHL Eq. (29)

```text
nabla_l(u^l S_mn)=2u^r u_[m nabla_|l|(u^l S_r|n)]
```

contains `nabla(uS)` terms, whereas the variational equation contains explicit `Omega` terms. The two may be equivalent after substituting `D_u b_i=Omega_i^j b_j-A_i u` and the Frenkel condition. That equivalence has not been derived. They are **not algebraically identical on inspection**.

## Effective stress

The book displays

```text
epsilon_eff = epsilon - c^2 S^2
p_eff       = p - c^2 S^2
```

plus a derivative-spin term in Eq. (4.7). The project writes `q=kappa*s^2/4`. If `s^2=sigma^2=4*S^2`, then `q=kappa*S^2`. If `s^2=S^2`, then `q=kappa*S^2/4`. The book coefficient is `c^2 S^2`; matching `kappa` requires the gravitational-coupling convention, which has not been established. The coefficient conversion is **UNRESOLVED**.

## Cosmological reduction

The isotropic form `rho_eff=rho-q`, `p_eff=p-q` is recovered structurally if the derivative-spin term vanishes or is absorbed. The value of `q` is one of

```text
q = kappa*S^2       (if s^2=4S^2)
q = kappa*S^2/4     (if s^2=S^2).
```

Both are positive rescalings of the same reduced model. The Phase 15 theorem is invariant in form: a positive `R` rescales both thresholds and preserves the no-overlap result. The numerical bounce scale is not invariant.

## Classification

- **Established literature:** book variational construction; BHL Eq. (29).
- **Independently reproduced:** `S^2=sigma^2/4`; antisymmetric `Omega` preserves `sigma^2`.
- **New derivation:** the specific-versus-density factor-four conversion.
- **Conditional result:** `S^2 proportional to n^2` for conserved number and specific spin.
- **Unresolved:** exact BHL equivalence, `c^2` to `kappa` conversion, full constrained principal symbol.
