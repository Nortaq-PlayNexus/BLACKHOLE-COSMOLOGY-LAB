# Phase 9 — alternative spin models

## 1. Rule of comparison

The four models below are not relabelings of one another.  Each keeps its own
coefficient, pressure sign, conservation law, spin normalization and closure.
No coefficient is copied from one model into another.

| Model | Matter description | Coefficient source | Status |
|---|---|---|---|
| A | selected random-spin/Weyssenhoff | `q=kappa*(hbar*c)^2*n_f^2/32` | conditional reduced model |
| B | Dirac-spinor effective source | `q_D=9*kappa*(hbar*c)^2*n_f^2/16` | separate thermodynamic branch |
| C | kinetic/statistical spin hydrodynamics | not selected | blocked |
| D | general anisotropic effective matter | phenomenological | conditional, not spin-derived |

## 2. Model A — selected Weyssenhoff random-spin reduction

Equations:

```text
rho_eff = rho-q
p_eff   = p-q
q       = alpha*n_f^2,   alpha=kappa*(hbar*c)^2/32
p       = w*rho
W       = (1+w)*rho-2*q
c_s^2   = [w*(1+w)*rho-2*q]/W.
```

Causal domain for `0<=w<=1`, `W>0`:

```text
x <= w*(1+w)/2.
```

Positive acceleration:

```text
x > (1+3w)/4.
```

Result: no common point for `0<=w<1`; `w=1` is degenerate at `W=0`.

Energy conditions: at the causal bound all standard conditions hold.  The
bounce threshold is the SEC boundary.

Unresolved: the full Weyssenhoff derivative stress, heat flux, anisotropic
stress, boundary spin, and coupled principal symbol.  Model A is a conditional
ensemble reduction, not the full theory.

## 3. Model B — Dirac-spinor formulation

This model is derived from its own source, not by changing a sign in Model A.

Source-level result (Popławski, arXiv:1111.4595v2, Eq. (10) and Eqs. (11)-(12);
Cubero–Popławski, arXiv:1906.11824v1, Eqs. (4)-(7)):

```text
rho_eff = rho-q_D
p_eff   = p+q_D
q_D     = 9*kappa*(hbar*c)^2*n_f^2/16
        = 18*q_MoA   (only if the same n_f is used;
                      the normalizations are not thereby interchangeable).
```

The pressure correction is positive.  With `q_D=alpha_D*n_f^2`, the reduced
principal symbol gives

```text
W_D = rho_eff+p_eff = (1+w)*rho
c_D^2 = w+2*q_D/rho
      = w+2*x_D,   x_D=q_D/rho.
```

Acceleration:

```text
a_ddot/a = -(kappa/6)*[(1+3w)*rho+2*q_D]
         = -(kappa/6)*rho*[(1+3w)+2*x_D].
```

For `w>=0` and `q_D>=0`, the bracket is strictly positive.  Therefore
`a_ddot<0`: the spin correction enhances gravitational attraction.  There is
no regular positive-acceleration bounce in this branch for nonnegative `w`.

At a turning point `H=0`, the acceleration is still negative (unless the
source variables vanish), so the turn is a maximum or a crunch, not a bounce.

Causal domain for `w>=0`:

```text
x_D <= (1-w)/2.
```

For radiation `x_D<=1/3`.  At the causal upper bound `c_D^2=1`.

The source's claimed "cusp-like bounce" is not a regular turn: the inspected
paper explicitly describes a cusp and a discontinuity of the expansion scalar.
A discontinuity is not a `C^2` bounce and requires a distributional source
analysis.  For nonnegative `w` the smooth acceleration is negative.

Exotic `w<0`: an algebraic causal window with positive acceleration can be
written for `-1<w<-1/2`, but it requires dark-energy-like matter, has no
derived thermodynamic closure in this project, and is not a radiation collapse
model.  It is recorded as an exotic conditional window, not as a physically
defensible bounce.

Energy conditions: `W_D=(1+w)*rho` is the NEC quantity.  The SEC is

```text
rho_eff+3*p_eff = (1+3w)*rho+2*q_D.
```

The positive-acceleration condition is SEC violation.  For `w>=0`, the spin
term makes the SEC harder to violate, not easier.

## 4. Model C — kinetic or statistical spin hydrodynamics

A kinetic description would require:

* a distribution function `f(x,p,S)` on phase space and spin;
* a spin kinetic equation;
* a collision or relaxation term;
* a power-counting scheme;
* an equation of state and thermodynamic identities;
* a dissipative constitutive closure (heat flux, anisotropic stress, spin
  polarization);
* initial and boundary data;
* a derivation of isotropy or of the magnitude of anisotropy.

The existing spin-hydrodynamic literature supplies framework context
(Florkowski et al., arXiv:1705.00587; Speranza, arXiv:1901.00352), but the
project has not selected a kinetic model or collision term.  It is therefore
not possible to derive `q(n_f)`, an effective equation of state, or a principal
symbol for this model.

Status: **BLOCKED**.  This is not evidence for or against a bounce.

## 5. Model D — general anisotropic effective matter

The general spherical source is

```text
(rho, p_r, p_t, Q)
```

with the exact conservation equations

```text
D_t(rho)+(rho+p_r)*H_r+2*(rho+p_t)*H_perp
  +D_r(Q)+2*Q*(U/R+a_r)=0

D_t(Q)+2*Q*(H_r+H_perp)+D_r(p_r)
  +(rho+p_r)*a_r+2*(p_r-p_t)*U/R=0.
```

This is a phenomenological model unless a constitutive theory is supplied.
It has more freedoms than Model A: independent radial and tangential
pressures, heat flux, and anisotropy.  It can make one expansion scalar turn
while another continues to contract.  It is not equivalent to the
Weyssenhoff source, and it must not be described as one.

What it can do:

* evade the single scalar inequality by changing the relevant pressure
  combination;
* allow a local areal-radius turn in principle;
* model dissipative or anisotropic matter.

What it cannot do without more assumptions:

* establish a regular bounce;
* establish a volume-expansion turn;
* establish untrapping or a separate universe;
* derive the pressures and heat flux from spin.

Energy conditions and characteristic speeds must be rederived for each chosen
constitutive model.  No such model is selected here.

Status: **CONDITIONAL**, with no claimed bounce.

## 6. What each alternative actually changes

| Model | Removes the Phase 8 obstruction? | Physical justification | Remaining problem |
|---|---|---|---|
| A | no | selected statistical reduction | causal bound precedes bounce |
| B | not for `w>=0`; spin makes acceleration more negative | separate Dirac source | cusp, no regular turn; thermodynamic closure |
| C | not determined | kinetic framework exists | no selected kinetic model or collision term |
| D | only by adding new functions | phenomenological | underived pressures/flux; no regular solution |

Model B is not a rescue for Model A: it has a different pressure sign and a
different coefficient.  Model D is not a rescue either: it replaces the
obstruction with new assumptions.

## 7. Result

> No alternative investigated here provides a physically defensible regular
> causal bounce.  Model B has no positive-acceleration bounce for nonnegative
> `w`.  Model C is blocked by missing microscopic closure.  Model D can evade
> the scalar inequality only by introducing underived anisotropic or
> dissipative freedoms.  The alternatives are not equivalent to Model A.
