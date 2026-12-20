# Literature equation comparison

## Inspected full texts

| Source | Availability | Equations inspected |
|---|---|---|
| Brechet, Hobson, Lasenby (2007), arXiv:0706.2367v2 | Full HTML | Eq. (22) spin scalar; Eq. (23) effective GR equation; Eq. (24) effective stress; Eq. (28) equation of state; Eq. (29) spin field equation |
| Giri, De Laurentis, et al. (2022), arXiv:2206.12907v1 | Full HTML | Eqs. (5a)-(5c) EC field equations; Eq. (6) combined conservation; Eqs. (7a)-(7b) energy-momentum and spin conservation |
| Obukhov–Korotky (1987) | Full text unavailable | none |
| Ray–Smalley (1983) | Full text unavailable | none |

## Brechet–Hobson–Lasenby

BHL define

```text
S^2 = (1/2) S_mn S^mn >= 0.
```

Their effective source is

```text
T^s_mn = (rho_s+p_s)u_m u_n - p_s g_mn
         - 2(g^{rho lambda}+u^rho u^lambda)
           nabla_rho[u_(m S_n)lambda]
```

with

```text
rho_s = rho - kappa*S^2
p_s   = p   - kappa*S^2
p     = w*rho.
```

They attribute the effective-GR reduction with the Frenkel condition to Obukhov–Korotky.

**Normalization discrepancy to investigate:** the project uses

```text
q = kappa*s^2/4
rho_eff = rho - q
p_eff   = p - q.
```

If BHL’s `S^2` were identified with the project’s `s^2`, the corrections would differ by a factor 4. BHL’s spin normalization is not proven equal to the project’s. The Naive identification is rejected; a conversion would need the full spin definitions.

## 2022 post-Newtonian paper

The 2022 paper works directly in Einstein–Cartan theory. Its conservation laws are

```text
nabla_star_nu T_mu^nu = 2 T_lambda^nu S_mu_nu^lambda - tau_nu_rho_sigma R_mu_sigma^nu_rho
nabla_star_lambda tau_mu_nu^lambda = T_[mu nu].
```

These are the generalized energy-momentum and spin conservation equations. They are a cross-check on the structure of the EC matter system, not a derivation of the project’s ensemble closure.

## Equivalence status

| Question | Status |
|---|---|
| Is BHL equivalent to the project Weyssenhoff branch? | CONDITIONAL: same structural stress and transport, different normalization |
| Is BHL equivalent to Obukhov–Korotky? | UNRESOLVED: BHL cite OK, but OK full text was unavailable |
| Is Ray–Smalley equivalent to OK? | UNRESOLVED |
| Is the 2022 PN formulation equivalent to the project? | CONDITIONAL: same EC framework, different approximation and spin normalization |

No formulations are merged.
