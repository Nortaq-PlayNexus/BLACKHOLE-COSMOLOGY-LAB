# Phase 6 — numerical method specification

## 1. Implementation decision

**No dynamical numerical method is implemented.**

The scientific equation/well-posedness gate returned **NO-GO** before a
method-of-lines, finite-volume, or finite-difference solver could be
justified. No `research/v6/engine/` directory is created. This avoids
presenting an arbitrary closure or gauge choice as an Einstein–Cartan
simulation.

## 2. Why a scheme cannot repair the gate

A time integrator requires a defined right-hand side and a defined set of
state variables. Phase 6 does not yet have a source-backed choice for:

* radial and tangential spin-corrected stresses;
* spin-induced heat flux;
* spin orientation/correlation transport;
* thermodynamic variables and effective sound speeds;
* constraint-compatible outer fluxes;
* the boundary contortion/spin jump.

Choosing a discretization first would hide these missing equations inside
numerical assumptions.

## 3. What was actually implemented

The isolated validation code implements only:

1. direct SymPy reconstruction of the general diagonal spherical
   Levi–Civita geometry;
2. direct divergence checks for the diagonal anisotropic source;
3. symbolic checks of the selected scalar random-spin identity;
4. direct checks of homogeneous and local geometric reductions;
5. independent reading and recomputation of the Phase 5 trapped initial
   slice;
6. deterministic JSON artifact and SHA-256 generation.

These are gate checks, not time evolution.

## 4. Numerical validation status

| Requirement | Status |
|---|---|
| method of lines | **NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED** |
| finite-volume flux law | **NOT IMPLEMENTED** |
| adaptive time integration | **NOT IMPLEMENTED** |
| temporal convergence | **NOT TESTED** |
| radial evolution convergence | **NOT TESTED** |
| constraint damping/projection | **NOT IMPLEMENTED** |
| dynamic center treatment | **NOT TESTED** |
| dynamic outer boundary | **NOT TESTED** |
| conservation history | **NOT TESTED** |
| solver stability region | **NOT TESTED** |

The Phase 5 radial grid convergence remains a historical initial-data result;
it is not relabelled a Phase 6 time-convergence result.

## 5. Future GO criteria

Before any solver is added, a future phase must:

1. select and derive the full matter closure;
2. reduce the spin transport equations in spherical symmetry;
3. derive the complete source including `p_r`, `p_t`, and flux;
4. produce a principal symbol and characteristic analysis;
5. specify gauge, center, and outer boundary data;
6. prove or numerically verify constraint propagation;
7. preregister radial and temporal convergence tests.

Only then should a numerical method be selected against the actual PDE
structure.
