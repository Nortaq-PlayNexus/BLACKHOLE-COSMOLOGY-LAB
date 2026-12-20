# Phase 16 literature recovery

## Status: PARTIAL / CONDITIONAL

## Retrieved full texts

| Source | Access | SHA-256 | Notes |
|---|---|---|---|
| Negreanu (2018), *Modified Gravity with Torsion*, Cambridge thesis | PDF, 1,255,437 bytes | `510e7f519e5ef8c75a81452f054c6455a1b08b0e2bf2a007ebcf44b9cbe3440b` | Chapter 4 and Appendix A inspected |
| Pasmatsiou, Tsagas and Barrow, *Kinematics of Einstein-Cartan universes* | PDF, 160,441 bytes | `267866944a6871291e1af815d3e5ae1b039942bb5da9607229b83935e5390233` | Retrieved; not yet equation-by-equation audited |

## Failed retrievals

- Ray–Smalley (1983) third-party PDF: connection reset by the remote host.
- de Ritis et al. (1983) third-party PDF: same host, connection reset.
- Hashemi et al. (2015) Springer PDF URL returned a 3,038-byte HTML page, not a PDF.
- Obukhov–Korotky (1987): no accessible full text obtained.

No source is claimed as inspected unless its full text was actually obtained.

## Negreanu thesis: relevant content

Chapter 4.1, pp. 105–108, describes the Obukhov–Korotky formulation (her Ref. [89]):

- Starting action Eq. (4.1): `S = integral d^4x h [ R~/(2*kappa) + L_m ]`.
- Field equations Eq. (4.2): Einstein–Cartan equation plus the torsion–spin equation.
- Conservation laws Eqs. (4.3)–(4.4): total angular momentum and energy–momentum with torsion terms.
- Weyssenhoff ansatz Eq. (4.5): `S^mu_nu = u^[mu P^nu]` (as displayed in the thesis).
- Frenkel condition `S^mu_nu u_nu=0`.
- Obukhov–Korotky Lagrangian Eq. (4.6), with independent variables including the tetrad, connection, multipliers, internal energy, particle density, spin-per-particle, velocity and tetrad/spin variables.
- Effective GR equations and spin field equation Eq. (4.7).
- Effective stress Eq. (4.8).
- Effective energy density and pressure Eq. (4.9): `rho_s=rho-kappa*S^2`, `p_s=p-kappa*S^2`.

## Scientifically important statement

The thesis reports (p. 107) that in the Obukhov–Korotky formulation **spin is conserved if and only if the fluid elements have no acceleration** (`a^mu = u^nu nabla_nu u^mu = 0`).

If correct, this is directly relevant to the project’s spherical model, which retains a nonzero lapse acceleration `a_r`. The assumption `q proportional to n_f^2` along all worldlines would then be incomplete in accelerating regions. This is a conditional finding from a secondary transcription; it must be checked against the original OK equations before being used.

## Effect on the Phase 16 blocker

The blocker is narrowed, not removed:

- A viable OK Lagrangian is described in an accessible secondary source.
- The original OK equations are still not directly inspected.
- The acceleration condition may invalidate the project’s scalar spin-scaling assumption in inhomogeneous collapse.
- Ray–Smalley and de Ritis primary copies could not be retrieved.

## Update: further retrieval attempts

- All five APS PDF endpoints for the Ray–Smalley / Ray–Smalley–Krisch papers returned **HTTP 403** with HTML, not PDFs.
- The electronicsandbooks host for Ray–Smalley (1983) and de Ritis et al. (1983) reset the connection.
- The Springer URL for Hashemi et al. returned HTML, not a PDF.
- Obukhov–Korotky remains directly inaccessible.

No new primary Ray–Smalley or de Ritis text was obtained.

## Scientific consequence for the project

The OK formulation, as transcribed by Negreanu, reports spin conservation only when the fluid acceleration vanishes. The project’s inhomogeneous spherical model explicitly retains `a_r = D_r(log N)`. Therefore:

**CONDITIONAL RESULT:** in an accelerating region, the project’s assumption `q proportional to n_f^2` is not guaranteed by the OK spin equation. The Phase 15 closure theorem (`s=2` from effective continuity) remains valid for the declared `q proportional to n^s` family, but its physical applicability to accelerating collapse depends on the missing acceleration source.

This is a secondary-source finding and must be checked against the original OK equations before being treated as established.

## Next decisive step

Independently reproduce the OK field equations from Negreanu’s transcribed Lagrangian Eq. (4.6), derive the acceleration term in the spin-conservation law, and compare it with the project’s transport equation.
