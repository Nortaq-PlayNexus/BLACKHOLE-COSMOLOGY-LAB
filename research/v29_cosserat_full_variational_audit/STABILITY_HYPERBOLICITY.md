# Stability and hyperbolicity (C23)

## 1. Scope and reduced equations

The audit tests the spin–triad sector in a fixed flat background with fixed `u=(1,0,0,0)` (left fixed for the reduced linearization), and homogeneous expanding FLRW with `θ=3H`. The transport equation derived in C18 is, for a canonical non-double-counted choice (`α=0`):
```text
D_u S^{ij} + θ S^{ij} = [Ω,S]^{ij} ,
Ω^LC_{ij} + Ω^K_{ij} = h_{ij}(S)  (constitutive equation),
```
where `h_{ij}` are the entries of the reduced gradient `h_a=∂H/∂x_a`. For flat static backgrounds `θ=0`, `D_u=∂_t`, and `Ω^K` is algebraic in `S` through the U-05a solution. The spin-triplet flow is **first order in time** in the fixed-`u` reduction; there is no second-order time derivative or spatial gradient term for the spin-triad variables alone. This is not a standard second-order wave system with a principal symbol. Full fluid+metric+torsion perturbations require the missing complete gravity closure and are reported separately as **OPEN**.

Three model families are tested:
```text
quadratic isotropic:       H = a Q ,                    Q = S_ijS^{ij} = 2(x1²+x2²+x3²)
nonlinear isotropic:       H = b Q² + c Q
anisotropic uniaxial:      H = a Q + d (m·s)² ,          s = (S23,-S13,S12)
biaxial extra test:        H = a Q + d1 (b1·x)² + d2 (b2·x)²
```
The biaxial model is an additional parameter-dependent test, not one of the three named v28 requirements. All finite-spin backgrounds are chosen to be genuine stationary solutions (`rhs(x_bg)=0`) before linearization.

## 2. Minkowski spinless background (`S0=0`)

At `S0=0`, the commutator term `[Ω,S]` is quadratic in the spin perturbation, so the linearized spin-triad flow has zero Jacobian:
```text
δxdot = 0  (flat static),
ω(k) = 0 for all spatial k  (first-order, no spatial spin gradients) .
```
Numerically the linearized eigenvalues are zero to `< 1e-10` for all tested models. Consequences:
- **no ghost from a second-order kinetic sign** in this sector because there is no quadratic velocity term; the kinetic term is first order;
- the Hamiltonian energy is `H_spin(S)`; if its Hessian is not positive definite (e.g. `a<0` in `aQ`, or `b<0` in `bQ²+cQ`), the Hamiltonian is unbounded below/negative on directions in spin space — a ghost-like/runaway instability in the energy, even though the linearized zero-background flow is zero;
- no spin-gradient instability in this reduced model, but also **no finite non-zero characteristic speed/wave propagation** for the spin-triad modes: the spin sector is non-propagating (`ω=0`) at this order. Calling it "hyperbolic" would be misleading.

All tested models have `max Re(eigenvalue) ≤ 1e-9` at `S=0`; quadratic and nonlinear isotropic Hessians are positive for positive `a,b,c`; indefinite anisotropic models fail positivity for `d < -2a` in the `m`-direction (example `d=-2.5, a=0.8` has negative Hessian eigenvalue).

## 3. Homogeneous finite-spin background

For isotropic `H`, `Ω` is parallel to `S`, so the commutator vanishes identically for any `S`, including finite spin. Linearized stationary backgrounds therefore have neutral zero modes:
```text
quadratic isotropic:   eigenvalues (0,0,0) within 1e-10
nonlinear isotropic:   eigenvalues (0,0,0) within 1e-10
```
This is not asymptotic stability with a negative real part; it is neutral/frozen spin dynamics in flat space. In FLRW, damping `+θS=3HS` gives `δS∝a^-3` (decaying) even though the flat-space eigenvalues are zero.

For uniaxial anisotropic stationary backgrounds (`s∥m`):
```text
anisotropic d=+1.1:  eigenvalues 0, ±1.76 i   (pure precession, no real growth)
anisotropic d=-2.5:  eigenvalues 0, ±4.00 i   (still imaginary locally, but Hessian unbounded below for d<-2a)
```
The uniaxial quadratic model on the aligned equilibrium is a center (imaginary precession), not a real saddle. However the Hamiltonian is unbounded below in the full spin space when the Hessian becomes indefinite (`d<-2a`); this is a parameter-dependent energy/ghost pathology even if the aligned linear modes remain imaginary.

### Biaxial saddle failure

A biaxial anisotropic model
```text
H = aQ + d1 (b1·x)² + d2 (b2·x)² ,   a=0.8, d1=+1.1, d2=-1.1 ,
b1=(1,0,0), b2=(0,0,1)
```
has a genuine saddle equilibrium at `x_bg=(0,-0.7,0)` on the spin sphere. Linearization at that stationary background gives
```text
eigenvalues = { +1.54 , -1.54 , 0 } ,
```
i.e. a real exponentially growing spin mode. This demonstrates that parameter-dependent real instabilities are possible in the anisotropic constitutive class, not merely imaginary precession. The uniaxial model does not show this specific mode; the biaxial model is a counterexample to any claim that anisotropic quadratic constitutive laws are generically stable.

## 4. Weakly perturbed cosmological (FLRW) background

For homogeneous isotropic spin and `θ=3H`:
```text
D_u S^{ij} + 3H S^{ij} = 0  =>  S^{ij} ∝ a^-3 ,  δS^{ij} ∝ a^-3 .
```
The analytic residual for `S∝a^-3` at `H=0.5, a=e^{0.4}` is `< 1e-12` (`validation/STABILITY_HYPERBOLICITY.json`). Thus isotropic spin perturbations decay with expansion and do not oscillate.

For a linearized anisotropic mode with flat-space eigenvalue `λ`, expansion shifts the growth rate to `λ - 3H`. A real mode with `Re λ > 3H` can overcome dilution. The biaxial saddle `λ=+1.54` is an explicit example in flat space; depending on `H`, it can grow in FLRW. The script records the FLRW growth-rate computation for `H=0.3`.

**Fluid/metric perturbations:** hyperbolicity of the cosmological fluid requires a sound speed `c_s²=dp/dρ` satisfying `0≤c_s²≤1` for real causal characteristics in the simplest barotropic class. v28 does not specify `L_fluid` or an equation of state:
- `c_s²=0` (dust), `1/3` (radiation), `1` (stiff) are hyperbolic/causal in the reference perfect-fluid sense;
- `c_s²<0` is elliptic/gradient-unstable;
- `c_s²>1` is acausal.

The full coupled spin–torsion–metric principal symbol, characteristic speeds, and constraint propagation on FLRW were **not** computed because the nonlinear EC constraint closure and complete gravity action for the reference fluid are not solved. No claim of full cosmological hyperbolicity is made.

## 5. Kinetic signs and parameter-dependent failures

| Parameter/model | Failure or property |
| --- | --- |
| `a<0` in `H=aQ` | Hamiltonian Hessian negative; energy unbounded below / ghost-like spin sector |
| `b<0` in `H=bQ²+cQ` | `H→-∞` as `Q→∞`; unbounded below |
| uniaxial anisotropic `d<-2a` | Hessian indefinite/unbounded below; locally oscillatory on aligned equilibrium but global energy pathology |
| biaxial opposite-sign anisotropies | true saddle equilibrium with real linear growth (`λ=+1.54`) |
| FLRW `H` smaller than a real growth rate | growing spin perturbation overcomes expansion |
| fluid `c_s²<0` | gradient/elliptic instability |
| fluid `c_s²>1` | acausal propagation |
| all reduced spin backgrounds | spin-triad sector non-propagating (zero-frequency modes); no standard second-order hyperbolicity established |

## 6. C23 verdict and limitations

**C23 verdict:** **FAIL** for unconditional stability/hyperbolicity; the reduced sector is first order and non-propagating, has parameter-dependent ghost/unbounded-Hamiltonian failures and a genuine biaxial saddle real instability, and the full coupled FLRW principal-symbol analysis is **OPEN**. The numerical tests themselves pass (`validation/STABILITY_HYPERBOLICITY.json` status PASS as audit checks with `hyperbolicity_unconditional=false`).

Limitations:
- fixed flat background and fixed `u` for the spin-triad linearization; metric/tetrad/fluid perturbations not solved;
- zero frequencies are non-propagating modes, not a nonlinear well-posedness proof;
- anisotropic scan is a representative parameter sample, not an exhaustive nonlinear stability analysis;
- fluid EOS sound speeds are representative because `L_fluid` is unspecified in v28;
- no curved EC nonlinear background or bounce is tested.

Evidence: `validation/STABILITY_HYPERBOLICITY.json`; script `scripts/stability_hyperbolicity.py`.
