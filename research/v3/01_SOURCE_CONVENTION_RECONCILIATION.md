# Phase 3 report 01 — Source-convention reconciliation

**Status:** complete as a literature and equation audit
**Conclusion:** two distinct matter reductions are present; they must not be
merged into one v2 model.

## 1. Question and evidence boundary

The question was whether the displayed Einstein–Cartan effective sources

```text
rho_eff = rho - alpha*n_f^2
p_eff   = p   - alpha*n_f^2
alpha   = kappa*(hbar*c)^2/32
```

and

```text
rho_eff = rho - alpha*n_f^2
p_eff   = p   + alpha*n_f^2
alpha   = 9*kappa*(hbar*c)^2/16
```

are equivalent notation, a transcription error, or different physical
assumptions. The audit treats displayed equations as quoted source data,
then performs the algebraic comparisons independently. It does not infer
equivalence from two papers citing one another.

## 2. Source comparison

| Source | Inspected content | Disposition |
|---|---|---|
| Hehl, von der Heyde & Kerlick (1974), DOI `10.1103/PhysRevD.10.1066` | Foundational spin/torsion field equations and spin-fluid result cited by the later papers | foundational reference; the cited result is not silently re-derived as a quotation |
| Popławski (2012), arXiv `1111.4595v2`, eqs. (1)–(10) | Cartan equation; general torsion-eliminated source; completely antisymmetric Dirac spin; `epsilon_tilde=epsilon-alpha*n^2`, `p_tilde=p+alpha*n^2`, `alpha=9*kappa/16` | Dirac-spinor branch |
| Popławski (2012), arXiv `1111.4595v2`, text after eq. (10) | Weyssenhoff/Hehl–von der Heyde–Kerlick spin-fluid approximation; `s^2=n^2/8`; both effective corrections negative with `alpha=kappa/32` | random-spin-fluid branch |
| Popławski (2016), arXiv `1410.3881v2`, Section 2 eqs. (1)–(3) | Cartan and torsion-eliminated Einstein equations | common ECSK foundation |
| Popławski (2016), arXiv `1410.3881v2`, Section 3 eqs. (4)–(9) | Spin-fluid tensor, random-spin average, `s^2=(hbar*c*n_f)^2/8`, negative corrections to both density and pressure | v1-compatible branch |
| Popławski (2016), arXiv `1410.3881v2`, Section 4 eqs. (10)–(12) | Friedmann equations and conservation law using the negative-both branch | v1-compatible branch |
| Popławski (2016), arXiv `1410.3881v2`, introductory discussion | Displays the alternative Dirac-style positive pressure correction and `9/16` coefficient before the section-level spin-fluid derivation | internal presentation inconsistency retained, not repaired |
| Cubero & Popławski (2020), arXiv `1906.11824v1`, eqs. (4)–(7) | Explicitly displays `epsilon_tilde=epsilon-alpha*n_f^2`, `p_tilde=p+alpha*n_f^2`, `alpha=9*kappa/16`; derives its own first-law relation | Dirac-spinor branch; not a v1 cross-check |
| Popławski (2021), arXiv `2008.02136v2`, eq. (1) and eqs. (22)–(30) | Uses the negative-both spin-fluid source in the Tolman collapse reduction | v1-compatible collapse branch, subject to its own assumptions |

Primary URLs:

* <https://arxiv.org/html/1111.4595v2>
* <https://arxiv.org/html/1410.3881v2>
* <https://arxiv.org/html/1906.11824v1>
* <https://arxiv.org/html/2008.02136v2>
* <https://doi.org/10.1103/PhysRevD.10.1066>

## 3. Why the equations are not interchangeable

Let `q` denote the positive spin correction. Under the normalized radiation
and number laws used by v1,

```text
rho = rho0*(a/a0)^(-4)
p   = rho/3
n   = n0*(a/a0)^(-3)
q   = alpha*n^2 = q0*(a/a0)^(-6).
```

For the random-spin-fluid row,

```text
rho_eff = rho - q
p_eff   = p   - q

d(rho_eff)/dt + 3*H*(rho_eff+p_eff) = 0.
```

For the Dirac row, if the same raw scaling laws are retained,

```text
rho_eff = rho - q
p_eff   = p   + q

d(rho_eff)/dt + 3*H*(rho_eff+p_eff) = 6*H*q.
```

Thus the positive-pressure equation requires a different thermodynamic
evolution law. Cubero–Popławski equation (7), followed by equations
(9)–(12), supplies such a temperature-based relation. It is not legitimate
to copy only its pressure sign and coefficient into the v1 ODE while retaining
v1's separately conserved radiation and fermion number. The independent
SymPy result is recorded in
`artifacts/symbolic_audit.json`.

The coefficient ratio is

```text
(9/16)/(1/32) = 18.
```

A positive rescaling of a number-density variable can change a coefficient
presentation, but it cannot change the relative pressure sign. A rescaling
therefore cannot establish equivalence of the two complete effective
sources.

## 4. Classification of the discrepancy

The evidence supports the following classification:

1. **Not a harmless notation change.** The signs and coefficients alter the
   effective stress tensor and the continuity equation.
2. **Consistent with a formulation/matter-model change.** The negative-both
   result follows from the macroscopic Weyssenhoff/random-spin-fluid
   approximation. The positive-pressure result follows from the completely
   antisymmetric minimally coupled Dirac spin tensor and its bilinear
   averaging.
3. **Still an editorial/source inconsistency.** Popławski (2016) presents
   both forms in different parts of the same paper without a v1-ready
   reconciliation. This report does not declare one passage a typo because
   the alternative has an independent Dirac derivation in the cited
   literature.
4. **No forced equivalence.** The source catalogue and production
   implementation must name the matter reduction explicitly.

This is a source reconciliation, not a judgment that either matter reduction
is the uniquely correct macroscopic limit. Establishing that would require a
specified action, averaging procedure, state, and conservation/thermodynamic
closure.

## 5. Consequence for v1 and v2

* v1 remains unchanged and is correctly described as the
  Popławski/Hehl–von der Heyde–Kerlick random-spin-fluid effective model.
* Cubero–Popławski (2020) must not remain an unqualified cross-check for that
  model.
* A future implementation may include both branches only as explicitly named
  alternatives with separate closures.
* No Tolman, perturbation, or observational implementation should choose
  between them implicitly.

## 6. Negative and unresolved results

The audit did not determine:

* whether the two papers use exactly the same operational definition of
  `n_f` after macroscopic averaging;
* whether an action-level ensemble average selects one branch for the
  intended physical state;
* whether the 2016 introductory equations are an editorial carry-over,
  shorthand for the Dirac branch, or a substantive scope change;
* whether either homogeneous reduction provides valid EC junction data at a
  finite fluid surface.

Those are specification questions, not reasons to alter validated v1.
