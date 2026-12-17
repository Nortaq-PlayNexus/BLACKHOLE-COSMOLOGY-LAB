# Phase 5 — exterior matching report

**Final matching status:** `UNRESOLVED`

## 1. What was investigated

The phase specifies a candidate comoving surface `r=r_surface`, computes its
local induced data, and tests a smooth matter taper. It does not assume a
Schwarzschild or other exterior.

The local taper result is:

```text
p_eff(r_surface) = 0
```

with finite initial `A`, `N`, areal velocity, and Misner–Sharp mass. This is a
necessary interior condition for some vacuum no-shell constructions, not a
complete match.

## 2. Einstein–Cartan junction evidence

The inspected literature does not justify copying a Riemannian Israel
calculation into this model without additional choices:

* Arkuszewski, Kopczyński & Ponomariev (1975), DOI
  `10.1007/BF01629248`, presents EC matching/junction conditions for a
  Weyssenhoff-fluid setting.
* Bressange (2000), DOI `10.1088/0264-9381/17/13/304`, extends thin-shell
  formalism and requires a conservation constraint for a nonsymmetric
  source.
* Khakshournia & Mansouri (2020), arXiv:2006.04044v1, derives a generalized
  Israel relation under an explicit orthogonal torsion-discontinuity ansatz
  and continuity of tangential torsion.

Those approaches use different distributional assumptions and shell
variables. The Phase 5 matter specification has not selected one, derived
its sign conventions in full, or supplied the surface spin current.

## 3. Required data still missing

A defensible match would need:

1. the full first fundamental form on both sides;
2. the metric and boundary trajectory through time;
3. the Riemann and Cartan pieces of the second fundamental form;
4. the torsion/contortion jump convention;
5. the surface stress-energy and spin-current equations if a shell exists;
6. radial pressure and heat-flux boundary conditions;
7. an exterior solution satisfying the same EC field equations;
8. a global causal completion if horizon claims are made.

None of these can be recovered from the Phase 4 homogeneous mass formula or
from a single Phase 5 radial slice.

## 4. Experiment disposition

`V5-EXP-014` and `V5-EXP-015` pass the local taper/interior diagnostic with
`PASS_WITH_LIMITATIONS`. Their complete matching result is `UNRESOLVED`.
Profiles with nonzero surface pressure would fail the necessary local
pressure-free condition, but that failure would still not constitute a
general EC no-go theorem.

The project therefore makes no exterior, black-hole, white-hole, or
baby-universe claim.
