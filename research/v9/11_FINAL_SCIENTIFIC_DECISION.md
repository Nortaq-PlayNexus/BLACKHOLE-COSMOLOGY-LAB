# Phase 9 — final scientific decision

## 1. Decision

### **A — ORIGINAL MODEL BOUNCE CONDITION INCOMPATIBLE**

For the selected random-spin/Weyssenhoff reduced matter model, the independently reconstructed causal bound and positive-acceleration threshold have no common point for `0<=w<1`.

```text
selected model:  INCOMPATIBLE
all Einstein-Cartan theories:  NOT ruled out
baby universe:  NOT established
```

## 2. Required final answers

| # | Question | Phase 9 answer |
|---|---|---|
| 1 | Starting HEAD | `5c7a13a` |
| 2 | Phase 8 starting decision | C, NO-GO for a dynamical solver; scoped, not a theorem about all EC theories |
| 3 | Independent reconstruction of the causal bound | `q<=2*rho/9` for radiation, from the reduced matter principal symbol; exact for that block, not full EC causality |
| 4 | Independent reconstruction of the bounce condition | `q>rho/2` for radiation, a necessary positive-acceleration condition at a turning point, not sufficient |
| 5 | Are the inequalities genuinely incompatible? | Yes for `0<=w<1`; `w=1` meets only at the degenerate `W=0` boundary; closed curvature does not rescue it |
| 6 | Does the original model have a permitted bounce parameter domain? | No for a causal spin-supported homogeneous bounce |
| 7 | Do alternative equations of state change the result? | No for `0<=w<1`; `w=1` is degenerate; `w<0` or `w>1` is not a physically defensible causal route |
| 8 | Do alternative spin-fluid models change the result? | No physically defensible regular bounce is established. The Dirac branch has `a_ddot<0` for `w>=0`; kinetic spin hydrodynamics is blocked; anisotropic effective matter is conditional and not equivalent |
| 9 | Is an alternative model physically defensible? | None established in Phase 9 |
| 10 | Does any bounce condition survive the relevant causal and energy restrictions? | No spin-supported homogeneous bounce survives the reduced causal restriction. Alternative bounce definitions are not rescued; they remain blocked for lack of dynamics |
| 11 | Completed and blocked investigation totals | Register: 17 entries = 9 PASS, 6 CONDITIONAL, 2 BLOCKED, 0 FAIL, 0 NOT TESTED |
| 12 | Independent verification | SymPy audit: 27 checks, PASS, no historical import |
| 13 | Historical and Phase 9 tests | Root/Phase 1: 24; Phase 3: 4; Phase 4: 14; Phase 5: 20; Phase 6: 5 with `PYTHONHASHSEED=0`; Phase 7: 5; Phase 8: 5; Phase 9: 9; total 86 passed, 0 failed. An unseeded Phase 6 rerun hit a pre-existing hash-order-sensitive SymPy factorization and was terminated. |
| 14 | Artifact hashes | Phase 9 SHA-256 manifest passes; Phase 8 manifest and Zenodo receipt pass |
| 15 | Preservation | Historical phases, production code and `research/zenodo/` preserved |
| 16 | Final commit hash | Recorded in the session final report after the last commit; no push |
| 17 | Working-tree status | `research/v9/` changes committed; pre-existing `research/zenodo/` remains untracked |
| 18 | Pushed or published? | No |

## 3. Scientific explanation

The selected matter model has three independent densities:

```text
raw density:            rho
effective source:       rho_eff = rho-q
effective pressure:     p_eff   = p-q
spin correction:        q = alpha*n_f^2.
```

The acoustic speed of the reduced matter block is controlled by

```text
W = rho_eff+p_eff = (1+w)*rho-2*q
c_s^2 = [w*(1+w)*rho-2*q]/W.
```

For `W>0` and `0<=w<1`, the requirement that the acoustic mode be real and subluminal is

```text
q <= w*(1+w)*rho/2.
```

At a homogeneous turning point, the FLRW constraint plus conservation gives

```text
a_ddot/a = -(kappa/6)*[(1+3w)*rho-4*q],
```

so positive acceleration requires

```text
q > (1+3w)*rho/4.
```

The difference is

```text
(1-w)*(1+2w)*rho/4,
```

which is positive for `0<=w<1`.  The two conditions cannot both hold.  For radiation they are `q<=2*rho/9` and `q>rho/2`.

This is not an energy-condition conflict.  At the causal bound, the WEC, NEC, SEC and DEC all hold for `0<=w<1`.  At the acceleration threshold, only the SEC is saturated; the NEC and WEC still hold for `w<1`.  The conflict is that the acoustic mode becomes imaginary before the SEC is violated enough to accelerate.  At the threshold `c_s^2=-(1+2w)`; at a flat turn `c_s^2=w+2>1`.

The separate Dirac-spinor branch has `p_eff=p+q_D`, so its acceleration coefficient is `(1+3w)+2*q_D/rho`, which is positive for `w>=0`; the spin correction makes gravity more attractive, not less.  Its source-level "cusp" is not a regular turn.

No alternative investigated here supplies a physically defensible regular causal bounce.  This is a statement about the investigated models, not a proof that no Einstein–Cartan or quantum-gravity model can ever produce a new universe.

## 4. Plain-English explanation

Imagine a ball of matter collapsing.  The spin of the particles adds a little push outward, like a spring.  But the same spring also changes how ripples move through the matter.  We found that the ripples stop behaving like normal waves before the spring is strong enough to stop the collapse.  In the radiation case, the safe limit is `2/9` of the ordinary density, while turning the collapse around needs more than `1/2`.  Those numbers cannot both be true.

So this particular recipe cannot make a bounce without breaking its own mathematics.  That is a dead end for this recipe.  It is not a proof that no black hole can ever contain another universe in a different, better theory.  We have not built such a theory, and we have not shown a bounce, a horizon, or a baby universe.  The honest result is a well-supported no-go for the investigated model.
