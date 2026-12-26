# Constitutive closure and Weyssenhoff / Dirac limits (C19–C20)

All internal spatial components use the reduced variables `x=(S12,S13,S23)` with `S_ij S^{ij}=2(x1²+x2²+x3²)` (Euclidean internal spatial metric). The `(+---)` spacetime signature and `e_i·e_j=-δ_ij` are used.

## 1. C19 — constitutive models

From the C18 variation with respect to `S^{ij}`, defining reduced component derivatives `h_a=∂H/∂x_a` and antisymmetric matrix entries `h_{12}=h_1`, `h_{13}=h_2`, `h_{23}=h_3`:
```text
Ω^LC_{ij} + (1+2α) Ω^K_{ij} = h_{ij}  (on the three independent components).
```
The triad variation gives, after integration by parts along `u`,
```text
D_u S^{ij} + θ S^{ij} = [Ω^LC,S]^{ij} + (1+2α)[Ω^K,S]^{ij} ,
[Ω,S] = ΩS-SΩ .
```
The reduced derivatives and formal tensor partial derivatives differ by a factor `2` for `Q=S_ijS^{ij}=2∑x_a²`; the factor must be specified to compare `Ω_ij=∂h/∂s^{ij}` statements.

### 1.1 Quadratic isotropic
```text
H = a(n) S_ij S^{ij} = 2 a(n) ∑ x_a² .
```
```text
h_a = 4 a x_a ,      Ω = 4a S    (on independent entries)
=> [Ω,S] = 0 identically.
```
Result: no material-frame precession. In flat static transport `D_uS=0`; in FLRW `D_uS^{ij}+θS^{ij}=0` gives `S^{ij}∝a^-3` for `θ=3H`. The model only gives parallel transport/dilution, not nontrivial spin evolution.

### 1.2 Nonlinear isotropic
```text
H = b(n)(S_ij S^{ij})² + c(n) S_ij S^{ij} = b Q² + c Q .
```
```text
h_a = 4(2bQ+c) x_a ,      Ω = 4(2bQ+c) S    (on independent entries)
=> [Ω,S] = 0 identically.
```
Result: still parallel transport, no precession. The constitutive nonlinearity changes the scalar angular velocity/energy relation but cannot generate a commutator because `Ω` is parallel to `S` at every point. The numerical check gives `||[Ω,S]|| = 0` (quadratic `1.57e-16`, nonlinear `0` in the tested sample).

### 1.3 Anisotropic model with a material direction
Let `m` be a fixed unit vector in the body-fixed material frame and `s` the dual axial spin vector, `s=(S23,-S13,S12)`. Define
```text
H = a(n) S_ij S^{ij} + d(n) (m·s)² .
```
For `m=(1,1,1)/√3` the numerical test gives
```text
||[Ω,S]|| = 0.895  (nonvanishing) ,
```
and the flat-space ODE integration shows non-trivial spin precession with `Q=S_ijS^{ij}` conserved to `1.85e-15` and `H` conserved at the same order. The precession is a direct consequence of `Ω` not being parallel to `S`; it requires a preferred material direction `m`.

**Physical interpretation and non-claim:** `m` is a book-keeping body-fixed direction in the material frame. It is not derived from a microphysical model, has no specified dynamics, and breaks the SO(3) isotropy of the internal constitutive law. No microphysical interpretation (e.g. an anisotropic solid, liquid crystal, or Dirac ensemble) is asserted.

### 1.4 C19 conclusion

| Model | Relation `Ω` vs `S` | Nontrivial spin precession? | Status |
| --- | --- | --- | --- |
| Quadratic isotropic `aQ` | `Ω=4aS` | NO; trivial co-rotation / parallel transport | Mathematically admissible; needs `a(n)` microphysics; no evolution beyond expansion |
| Nonlinear isotropic `bQ²+cQ` | `Ω=4(2bQ+c)S` | NO; still parallel transport | Mathematically admissible; nonlinearity does not produce precession |
| Anisotropic `aQ+d(m·s)²` | `Ω=4ax+2d(m·s)b` | YES relative to material frame | Produces precession, but requires an undrived preferred material direction `m` and is parameter-dependent in stability |

Thus the model class is not predictive until a specific `H_spin` and its microphysical origin/direction structure are supplied. The candidate's claim that the material-tetrad construction generically gives nontrivial first-order spin transport is only true for anisotropic `H`; isotropic closures give only parallel transport (still first-order in the sense of a nonzero kinetic term, but no precession).

## 2. C20 — Weyssenhoff limit

### 2.1 Conditions for the ideal Weyssenhoff limit

For the ideal Weyssenhoff fluid (no independent constitutive spin energy, algebraic torsion, standard minimal-EC spin normalization) the present action reduces only under the **special conditions**
```text
α = 0   (remove the independent L_Σ; the kinetic contortion term supplies the 1/2 source),
H_spin = 0   (no independent intrinsic spin energy),
closed manifold / fixed boundary (drop the Nieh–Yan boundary variation),
Frenkel implemented by the orthogonal triad.
```
Under these conditions:
1. `Ω^LC_ij+Ω^K_ij = Ω^RC_ij = 0` from the spin-density variation;
2. triad variation gives `D_u S^{ij}+θS^{ij}=0` because `[Ω^RC,S]=0`;
3. connection variation gives the U-05a source with `β_src=1/2`, so the torsion-eliminated quadratic spin term is
```text
L_eff = κ16 θ (1/16) Σ² = (κ_project θ/4) s² = q_min(β),
```
using `s²=½Σ²` and `κ16=2κ_project`, matching the minimal-EC normalization `q_min=(κ_project/4)s²`. The numerical comparison gives ratio `1.0` to `q_min(β)`.

In flat FLRW with a comoving orthonormal triad, `Ω^LC=0` and `θ=3H`, so
```text
S^{ij}_{(orthonormal)} ∝ a^-3 .
```
The relation to the U-06a coordinate scalings is
```text
S^{coord}_{ij} = a² S_{(orth)} ∝ a^-1 ,
S^{coord\,ij} = a^{-4} S^{coord}_{ij} ∝ a^-5 ,
σ^{v18}_{ij} = 2 S^{coord}_{ij}/a² ∝ a^-3 ,
```
which reproduces the U-06a torsion-free FLRW scaling `S_ij∝a^-1`, `S^ij∝a^-5`, `σ∝a^-3`. With the self-consistent U-05a contortion, Workstream B's `Δ^{μν}=0` holds (max residual `2.22e-16` in `cartan_holst_variation.py`), so the RC correction cancels in the ideal Weyssenhoff channel as found in U-06a.

**Why this is only conditional for v28:** v28 leaves `H_spin` unspecified and writes both the kinetic term and an independent `L_Σ` with `α=1/2`. That choice does **not** automatically sit in the ideal Weyssenhoff limit: it doubles the torsion source and quadruples the eliminated spin energy unless `α` is removed/renormalized. A generic `H_spin≠0` gives a Cosserat fluid with intrinsic spin response, not ideal Weyssenhoff matter.

### 2.2 Spin-current normalization

The kinetic contortion source is algebraically `(1/2)Σ^{μν}u^λK_{μλν}`, matching the U-05a Weyssenhoff spin-current channel that yields `q_min`. The numerical check in `weyssenhoff_dirac_limits.py` gives ratio `1.0` to `q_min` and independent validation gives source norm equivalence at rest and in boosted frames. The total antisymmetric projection of the Weyssenhoff current tensor `J^{μνλ}=Σ^{μν}u^λ` has norm ratio
```text
||J_totally-antisym|| / ||J|| = 1/√3 = 0.577350269... ,
```
so it is not a totally antisymmetric rank-3 current.

## 3. C20 — Dirac limit

### 3.1 Structural comparison

In `(+---)` with Dirac matrices and `σ^{μν}=(i/2)[γ^μ,γ^ν]`, the Dirac spin current is
```text
S_D^{ρμν} = (1/4) \barψ {γ^ρ, σ^{μν}} ψ ,
```
which is totally antisymmetric in all three indices (verified: residual `< 1e-12` for the Clifford algebra and spin-current permutation identity in the script; the totally antisymmetric projection retains norm ratio `1.0`). In the rest frame of a simple spin-up spinor the nonzero Dirac spin-current components include the full set of permutations of mixed components such as `S^{012}`, `S^{120}`, `S^{201}` with the signs required by total antisymmetry. By contrast the Weyssenhoff current `J^{μνλ}=Σ^{μν}u^λ` in the rest frame has `J^{ij0}=Σ^{ij}` only with the velocity index fixed last (plus the antisymmetric spin swap `J^{ji0}=-Σ^{ij}`), and lacks the remaining totally antisymmetric permutations; its total-antisymmetry norm ratio is only `1/√3`. The two currents are different Lorentz representations/projections; the Weyssenhoff current is only antisymmetric in its two spin indices.

The numerical script confirms:
- Clifford algebra residual `< 1e-12`;
- Dirac spin-current total-antisymmetry residual `< 1e-12`;
- Weyssenhoff current total-antisymmetry norm ratio `0.57735 ≈ 1/√3`, not `1`.

### 3.2 Coarse-graining assessment

A controlled coarse-graining of Dirac matter to the proposed material-tetrad/Cosserat action is **not established**. Obstacles are concrete, not merely technical:
1. Dirac spin current is totally antisymmetric, while the Weyssenhoff/Cosserat torsion source is the projected `Σ^{μν}u^λ` channel; a coarse-grained ensemble must generate both a totally antisymmetric spin current and the projected Weyssenhoff current, with additional currents/terms not present in the minimal action.
2. Dirac matter has no independent material triad/microrotation variable; the material orientation and antisymmetric spin density `S^{ij}` would have to emerge from a Wigner/ensemble or hydrodynamic coarse-graining with a choice of local frame and distribution.
3. The constitutive energy `H_spin(S,n)` and anisotropic material direction `m` are not fixed by the Dirac free Lagrangian; they would depend on the coarse-graining/entropy/ensemble assumptions.
4. The free Dirac Belinfante identity (Workstream A) holds on-shell in flat space and its corrected interacting extension passes, but it concerns the totally antisymmetric Dirac current; it cannot be directly transferred to the non-totally-antisymmetric Weyssenhoff current.

**C20 verdict:**
- **Weyssenhoff:** `CONDITIONAL`: derived only for `α=0`, `H_spin=0`, ideal algebraic torsion/closed manifold; matches U-05a normalization and U-06a FLRW scaling under those conditions.
- **Dirac:** `FAILED` for direct identification and `OPEN` for a controlled coarse-graining. No microphysical Dirac origin of `H_spin`, `m`, or the material triad is claimed.

## 4. Limitations

- `H_spin(S,n)` and the fluid equation of state are unspecified; no microphysical derivation.
- The anisotropic model's `m` is a fixed body-fixed direction; no dynamics, entropy, or microscopic origin.
- Weyssenhoff limit uses constant-torsion algebraic elimination and flat FLRW scaling; no nonlinear curved solution or inhomogeneous perturbation.
- Dirac comparison is structural/representation-level plus one rest-frame spinor; it is not an exhaustive no-go against all possible statistical coarse-grainings.
- No claim of a complete fundamental spin-fluid action; U-05 remains partial.

Evidence: `validation/SPIN_MODELS.json`, `validation/WEYSSENHOFF_DIRAC_LIMITS.json`, `validation/STABILITY_HYPERBOLICITY.json`; scripts `scripts/spin_models.py`, `scripts/weyssenhoff_dirac_limits.py`.
