# Constraint algebra and degrees of freedom (C22)

## 1. Scope and system

A full Dirac–Bergmann analysis of the complete coupled fluid + metric/tetrad + Lorentz-connection theory is not possible from v28 because the fluid current completion, gravity boundary terms, and full nonlinear constraint structure are not specified. What is rigorously computable is the **spin–triad sector** in a flat fixed background with fixed `u=(1,0,0,0)`. That reduced analysis is performed below; it is not extrapolated to the full field theory by field counting.

## 2. Reduced Lagrangian and primary constraints

Let `q^a`, `a=1,2,3`, be local coordinates on the material SO(3) orientation (a generic Euler-angle patch with `sin β ≠ 0` is used numerically), and let `x=(S12,S13,S23)`. The spatial triad is `e_j=R(q)e_j^{0}`, and the material angular velocity is
```text
Ω_ij(q,qdot) = -(R^T Ṙ)_ij =: A_{ij a}(q) qdot^a .
```
Then
```text
L_rot = (1/2) S^{ij} Ω_ij(q,qdot) - H_spin(x,n)
      = x^T V(q) qdot - H_spin(x,n) ,
V_{a b}(q) := Ω-component a for qdot^b = e_b  (a = (12,13,23)) .
```
At fixed `n`, canonical momenta are `p_a = ∂L/∂qdot^a` and `p_{x,a}`. The Legendre map gives
```text
p_a = π_a(q,x) := (V(q)^T x)_a ,       p_{x,a} = 0 .
```
Thus there are **six primary constraints**
```text
χ_a := p_a - π_a(q,x) ≈ 0        (a=1,2,3)
φ_a := p_{x,a} ≈ 0               (a=1,2,3) .
```
The Hessian of `L` with respect to velocities is zero: the Lagrangian is first order in `qdot` with `x` an independent auxiliary variable (not a second-order kinetic term).

## 3. Poisson-bracket matrix and classification

The only nonzero Poisson brackets among the primary constraints are
```text
{χ_a, φ_b} = -∂π_a/∂x_b = -V_{b a}  (up to the conventional sign of {.,.}) ,
{χ_a,χ_b} = 0 ,       {φ_a,φ_b} = 0 .
```
The 6×6 Poisson-bracket matrix in the order `(χ_1,χ_2,χ_3,φ_1,φ_2,φ_3)` is
```text
PB = [[ 0 , -M ],
      [ M^T, 0 ]] ,       M_{a b} = ∂π_a/∂x_b = V_{b a} .
```
`V(q)` is the invertible map from local SO(3) velocity coordinates to angular-velocity components on a generic Euler patch (`det V ≠ 0`). Numerically at three generic orientations:
```text
rank(PB) = 6 ,    nullity(PB) = 0 ,
PB singular values all positive,  M invertible .
```
Therefore:
- **second-class constraints:** 6;
- **first-class constraints in this reduced sector:** 0;
- **secondary constraints:** none (the stability conditions `χdot≈0`, `φdot≈0` fix the Lagrange multipliers through the invertible `M`, not new constraints);
- **gauge freedom in this reduced sector:** none from the triad orientations (no local SO(3) first-class generator).

The total Hamiltonian is
```text
H_T = H_spin(x) + λ^a χ_a + v^a φ_a .
```
Consistency `χdot_a≈0`, `φdot_a≈0` determines `v^a` and `λ^a` algebraically when `M` is invertible. The Dirac bracket makes `q` and `x` conjugate via `M^{-1}`; the reduced equations reproduce `qdot ↔ Ω = ∂H/∂x` and `xdot = [Ω,x]`.

## 4. Degrees-of-freedom count

The unconstrained canonical phase space has
```text
2 × (3 q + 3 x) = 12 dimensions .
```
With six second-class constraints (each removes one phase-space dimension in the Dirac bracket; the reduced space has `12-6=6` dimensions):
```text
reduced phase-space dimension = 12 - 6 = 6
physical canonical degrees of freedom = 6 / 2 = 3 .
```
Equivalently, the orthonormality constraints on three spatial triad vectors in 3D reduce 9 components by rank 6 to a 3-dimensional SO(3) orientation space; the numerical constraint Jacobian gives rank `6` and nullspace dimension `3`.

**Interpretation.** The material triad introduces **three physical first-order rotational degrees of freedom** (material orientation + its spin canonical momentum), not a hidden local gauge redundancy. In a generic `H_spin(S)` the spin magnitude is continuous (three independent components); if the intended fundamental theory is spin-1/2 Dirac matter with fixed spin magnitude, an additional microphysical constraint or coarse-graining condition would be needed, and is not present. This is a genuine extra microstructure sector relative to an ordinary perfect fluid.

## 5. Degenerate `H_spin=0` case

If `H_spin=0` (ideal Weyssenhoff limit), the constraints and PB matrix are unchanged (still six second-class, rank 6, no first-class), but the total Hamiltonian flow vanishes: `q` and `x` do not evolve, and `H_T` vanishes on the constraint surface after consistency sets multipliers to zero. This is a degenerate pure-boundary/static limit of the reduced spin-triad sector, not a gauge symmetry. In the full ideal Weyssenhoff action, the torsion-eliminated effective `S²` term from gravity/connection supplies the relevant coupling; that coupling is outside the fixed-background spin-triad Hamiltonian considered here.

## 6. Full coupled theory — NOT counted

The following are **not** included in the DOF count above:
- fluid variables `n`, `u^μ`, `J^μ`, `φ` and their constraints;
- lapse/shift/diffeomorphism constraints of gravity;
- local Lorentz connection/torsion constraints and Gauss-law-like constraints;
- nonlinear bracket closure and possible first-class constraints involving `u`, `e_i`, metric/tetrad and connection.

The candidate does not specify enough of the fluid/gravity action and boundary completion to perform that closure. In accordance with the directive, the full physical DOF count is therefore **OPEN** and is **not inferred from the number of fields**. The reduced result establishes only that, within the material-triad sector, the constraints are second-class and yield 3 rotational modes rather than an unphysical SO(3) gauge redundancy.

## 7. Limitations

- Fixed flat background and fixed fluid velocity; local Euler-angle patch avoids `sin β=0` coordinate singularities.
- The canonical analysis uses the reduced SO(3) orientation coordinates; equivalent unconstrained-triad analysis with all multipliers should give the same local constraint rank, but is not separately simulated.
- The `H_spin` Hessian does not affect the constraint rank; it affects stability (see `STABILITY_HYPERBOLICITY.md`).
- No full nonlinear Dirac–Bergmann bracket closure, no gravity gauge fixing, and no global topological analysis of SO(3)/RP^3 configuration space.
- No conclusion about whether the three rotational modes are physically viable at the quantum/microphysical level; only their classical canonical status is determined.

**C22 verdict:** reduced spin–triad constraint analysis **PASS** (6 second-class, 0 first-class, 3 physical DOF, 0 rotational gauge modes in the reduced sector); full coupled theory **OPEN**. Overall C22 gate is **CONDITIONAL**.

Evidence: `validation/CONSTRAINT_DOF.json`; script `scripts/constraint_dof_dirac.py`.
