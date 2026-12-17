# Phase 7 — candidate model comparison

## 1. Comparison criteria

Each candidate is evaluated against five questions:

1. Does it specify the spin variables and their transport?
2. Does it determine the averaged stress, including `Q`, `p_r`, and `p_t`?
3. Does it state the thermodynamic/number closure?
4. Does it provide a principal symbol and admissible state domain?
5. Does it provide center, material-boundary, and exterior data?

The project coefficient remains fixed in every comparison. A different source
branch is not used to fill a missing equation.

## 2. Models

### Model A — full covariant Weyssenhoff fluid

**Variables:** `u^a`, `rho`, `p`, `S_ab`, spin current, and the geometric
fields; after torsion elimination, the symmetric source also contains spatial
spin derivatives.

**Equations:** Cartan algebraic equation, metric/tetrad equation, material
stress (including derivative spin terms), BHL spin equation, number and
thermodynamic equations, and an equation of state.

**Strengths**

* closest to the variational Weyssenhoff construction;
* retains orientation, shear, acceleration, and spin-gradient couplings;
* does not assume `Q=0` or `p_r=p_t`.

**Gaps**

* the selected action/pseudogauge and thermodynamic variables must be fixed;
* the full radial reduction and constraint propagation have not been derived;
* a principal symbol for the coupled spin-metric system is not available;
* boundary spin/torsion data are not selected.

**Classification:** **NO-GO for solver authorization in Phase 7**. It remains
the target theory, not a closed implementation.

### Model B — explicit statistical-moment closure

**Additional assumptions**

```text
<S_ab>=0,
<S_ab S_cd>=(s^2/3)(h_ac h_bd-h_ad h_bc),
common u^a for the ensemble,
passive ideal spin transport,
commuting regular ensemble average,
s^2/n_f^2=(hbar*c)^2/8,
Q=0, p_r=p_t,
comoving no-flux material boundary.
```

**Equations**

```text
D_t(n_f)+n_f Theta=0,
D_t(rho-q)+(rho+p-2q)Theta=0,
D_r(p-q)+(rho+p-2q)a_r=0,
p=w rho,
q=alpha n_f^2.
```

**Strengths**

* the ideal spin tensor transport preserves the declared isotropic moment;
* the linear derivative stress vanishes in the commuting zero-mean ensemble;
* the remaining matter system has a calculable local principal symbol;
* the selected coefficient and signs remain unchanged.

**Gaps**

* it is a declared ensemble model, not a derivation from arbitrary
  microscopic matter;
* collision/relaxation, entropy, and polarization injection are excluded;
* the global Riemann–Cartan boundary/exterior problem is still separate;
* geometric gauge/constraint propagation and admissible data need an
  independent formulation.

**Classification:** **CONDITIONAL-GO as a theoretical reduced model**;
**not** a generic full-Weyssenhoff solver.

### Model C — kinetic/microscopic spin distribution

**Variables:** a distribution `f(x,p,S)` (or a density matrix/Wigner
function), particle momentum, spin orientation, and collision/source terms.
The Weyssenhoff moments would be derived from this distribution.

**Strengths**

* makes the ensemble and boundary injection concept explicit;
* can compute first and second moments rather than postulate them;
* can include polarization, collisions, and spin relaxation.

**Gaps**

* a specific relativistic spin kinetic equation and collision operator have
  not been selected for this ECSK project;
* moment truncation is a new closure problem;
* matching its stress/pseudogauge to the selected ECSK coefficient requires
  a derivation;
* the spherical characteristic and boundary analysis is not yet available.

**Classification:** **UNRESOLVED research route**. It is a possible future
closure, not a Phase 7 implementation.

### Model D — phenomenological perfect-fluid surrogate

**Definition**

```text
T^a_b=diag(rho-q,-(p-q),-(p-q),-(p-q)),
q=alpha n_f^2,
```

with effective conservation and a raw EOS, but with no spin tensor or
transport variables.

**Strengths**

* algebraically closed after choosing `p(rho,n_f)`;
* principal symbol can be inspected directly;
* useful as a sensitivity model if labelled honestly.

**Gaps**

* it does not prove the derivative stress averages to zero;
* it has no orientation or boundary spin data;
* its trajectories cannot be called full Weyssenhoff solutions;
* imposing raw and effective Euler equations together overconstrains
  inhomogeneous `q` unless `D_r q+2q a_r=0`.

**Classification:** **CONDITIONAL phenomenological model**, not evidence
for Model A.

## 3. Decision table

| Model | Closure | `Q,p_r,p_t` | Principal symbol | Boundary | Phase 7 disposition |
|---|---|---|---|---|---|
| A full Weyssenhoff | incomplete | unresolved | unresolved | unresolved | no solver |
| B statistical moments | explicit conditional | `0,p-q,p-q` | calculated locally | conditional material wall | theoretical conditional-go |
| C kinetic | not selected | moment hierarchy | not calculated | distribution-dependent | future work |
| D surrogate | explicit but non-spin | imposed scalar | calculated locally | phenomenological | comparison only |

## 4. Model-selection conclusion

Model B is the narrowest defensible way to retain the audited coefficient
while proving an isotropic ensemble reduction under explicit ideal
assumptions. Model D has the same equations after reduction but lacks the
spin argument and must be labelled as a surrogate. Model A remains
unresolved in its generic form, and Model C is a possible route to resolve
the microscopic assumptions rather than a result already in hand.

