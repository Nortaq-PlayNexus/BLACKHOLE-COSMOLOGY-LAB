# Phase 7 — source and convention register

## 1. Project convention

All project equations in this phase use:

```text
signature: (+---)
kappa:     8*pi*G/c^4
normalized calculations: G=c=hbar=1
s^2:       (hbar*c*n_f)^2/8
q:         kappa*s^2/4 = kappa*(hbar*c)^2*n_f^2/32
rho_eff:  rho-q
p_eff:    p-q
```

The Dirac-spinor reduction with `p_eff=p+q` and its distinct coefficient is
not used as a coefficient option. If it is mentioned, it is a separate
source branch and not evidence for the selected Weyssenhoff model.

## 2. Primary-source register

The machine-readable version is `artifacts/source_bibliography.json`.
Equations are transcribed only with the source's own notation first; the
project conversion is then shown separately.

| ID | Primary source and stable location | Exact material inspected | Source conventions and status |
|---|---|---|---|
| S1 | N. Popławski, *Nonsingular, Big-Bounce Cosmology from Spinor-Torsion Coupling*, arXiv:1111.4595v2, `https://arxiv.org/html/1111.4595v2` | Eq. (1) Cartan equation; Eq. (2) torsion-eliminated source; text after Eq. (10) spin-fluid reduction | Uses natural units in the Dirac section and a comoving `(+---)` form. Distinguishes Dirac and spin-fluid branches. Source-supported, coefficient not copied from the Dirac branch. |
| S2 | N. Popławski, *Cosmology with Torsion: An Alternative to Cosmic Inflation*, arXiv:1410.3881v2, `https://arxiv.org/html/1410.3881v2` | Sec. 2 Eqs. (1)–(3); Sec. 3 Eqs. (4)–(9); Sec. 4 Eqs. (10)–(12) | Explicitly gives the Weyssenhoff ansatz, Frenkel condition, derivative term, random-spin statement, `s^2=(hbar c n_f)^2/8`, and `q=alpha n_f^2`. This is the selected convention authority. |
| S3 | S. D. Brechet, M. P. Hobson & A. N. Lasenby, *Weyssenhoff fluid dynamics in a 1+3 covariant approach*, arXiv:0706.2367v1, `https://arxiv.org/html/0706.2367v1` | Sec. 2 Eqs. (1)–(17); Sec. 3 Eqs. (18)–(29); Sec. 5.4 Eqs. (97), (100)–(103); Sec. 8 | Explicitly states `(+---)`, uses torsion `Q` and spin `S` notation, and gives an effective stress with derivative spin terms and `dot S_<mu>=-Theta S_mu`. Its spin normalization is not identified with the project `s` without a conversion derivation. |
| S4 | F. W. Hehl, P. von der Heyde & G. D. Kerlick, *General relativity with spin and torsion and its deviations from Einstein's theory*, Phys. Rev. D 10, 1066 (1974), DOI `10.1103/PhysRevD.10.1066` | Foundational Weyssenhoff/random-spin spin-fluid result cited by S1–S3 | Foundational source; notation and normalization are retained as source-specific. No coefficient is transplanted without conversion. |
| S5 | P. Luz & F. C. Mena, *Local well-posedness of the initial value problem in Einstein-Cartan theory*, arXiv:2505.22590v1, `https://arxiv.org/html/2505.22590v1` | Sec. 2 Eqs. (1)–(12); Sec. 3 Eqs. (29)–(30); Secs. 4–5 and theorem in Sec. 5.4 | Uses `G=c=1`; defines torsion with `S_[alpha beta]^gamma`; derives geometric constraints/evolution and Leray–Ohya local well-posedness for sufficiently regular matter prescribed ab initio. It does not close Weyssenhoff matter. |
| S6 | Y. N. Obukhov & V. A. Korotky, *The Weyssenhoff fluid in Einstein-Cartan theory*, Class. Quantum Grav. 4, 1633–1657 (1987), DOI `10.1088/0264-9381/4/6/021` | Variational ideal spinning-fluid formulation and original Weyssenhoff–Raabe tensors | Primary variational source cited by S3. Used to identify Model A's constitutive origin; no unconverted coefficient is used. |
| S7 | J. R. Ray & L. L. Smalley, *Equation-of-state spinning fluids in the Einstein-Cartan theory*, Phys. Rev. D 35, 1185–1188 (1987), DOI `10.1103/PhysRevD.35.1185` | Variational equation-of-state alternatives | Primary evidence that an equation-of-state/variational choice is additional closure data. Not used to alter the selected convention. |
| S8 | H. P. de Oliveira, *Spinning fluids in the Einstein-Cartan theory: A variational formulation*, Gen. Relativ. Gravit. 25, 473–481 (1993), DOI `10.1007/BF00756966` | Variational formulation as an alternative to the original model | Separate formulation; used only in the candidate comparison. |
| S9 | S. Khakshournia & R. Mansouri, *Revisiting the Israel junction conditions in Einstein-Cartan gravity*, arXiv:2006.04044v1, `https://arxiv.org/html/2006.04044v1` | Sec. 2 Eqs. (1)–(6); Sec. 3 Eqs. (8)–(25) | Uses `G=c=1` and a torsion convention without the same factor-of-two normalization as S1/S3. Its junction result assumes a specified normal torsion discontinuity. It demonstrates boundary dependence, not a universal match. |
| S10 | G. F. Bressange, *On the extension of the concept of Thin Shells to the Einstein-Cartan Theory*, Class. Quantum Grav. 17, 2509 (2000), DOI `10.1088/0264-9381/17/13/304` | Thin-shell/distributional torsion framework cited by S9 | Alternative boundary prescription. Not selected as a hidden Phase 7 boundary condition. |
| S11 | W. Florkowski, B. Friman, A. Jaiswal & E. Speranza, *Relativistic fluid dynamics with spin*, Phys. Rev. C 97, 041901 (2018), DOI `10.1103/PhysRevC.97.041901`, arXiv:1705.00587; and E. Speranza, arXiv:1901.00352v1 | Spin hydrodynamics, spin-density conservation, polarization transport | A distinct kinetic/statistical spin-hydrodynamics branch, not ECSK Weyssenhoff. It is examined only as Model C context and never mixed with the selected EC coefficient. |
| S12 | Phase 3–6 project reports under `research/v3/`–`research/v6/` | Audited convention, spherical identities, initial-slice closure, and Phase 6 NO-GO | Internal evidence, not an external primary source. Reused with explicit scope limits. |

## 3. Equation provenance rules

* A source equation is not treated as a project equation until its signature,
  index placement, torsion definition, and spin normalization are recorded.
* S1–S2's selected random-spin scalar coefficient is retained.
* S3's derivative stress and spin transport are used structurally and
  symbolically; its `S` normalization is not silently equated to project `s`.
* S9–S10 show that a Riemann–Cartan boundary is a model choice involving
  torsion jumps and surface sources.
* S11 is not an alternative coefficient source for the selected model.

## 4. Source-level versus derived statements

**Source-level:** Cartan equation, Weyssenhoff ansatz, Frenkel condition,
effective stress structure, spin transport, and geometric EC Cauchy theorem.

**Derived in Phase 7:** correlation-tensor representation, isotropy
preservation under the source spin transport, spherical source decomposition,
heat-flux conservation equations, and the reduced-model principal symbol.

**Conditional:** commuting ensemble averaging with covariant differentiation,
common macroscopic flow for all microscopic spins, fixed spin variance per
fermion, no selective boundary polarization, and the reduced hyperbolic
domain.

