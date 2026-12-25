# U-05d report — canonical-to-Belinfante bridge and Holst quartic term

**Status:** additive continuation on branch `research/v19-u05d-belinfante-bridge-2026-12-25` (from v18 commit `d87df9f`).  
**Decision:** **B — explicit flat-space canonical-to-Belinfante bridge verified for the free Dirac field; derivative-order/Noether argument for the Holst quartic interaction; curved/interacting full Noether identity remains open.**  
**Programme status:** U-05 remains PARTIAL/NOT_RESOLVED overall.

## 1. Question

Canonical and metric/effective energy-momentum tensors are not identical in the presence of spin. U-05 asks for the Belinfante–Rosenfeld improvement relating them and for the role of the Holst/Immirzi parameter after torsion elimination. U-05d establishes the explicit Dirac bridge and tests how the Holst-generated quartic axial-current term enters.

## 2. Free Dirac canonical and spin currents

With signature `(+---)`, Dirac representation gamma matrices and

```text
L = (i/2)(barψ γ^μ ∂_μψ - (∂_μ barψ)γ^μψ) - m barψψ,
```

the canonical energy-momentum tensor is

```text
T_can^{μν} = (i/2)(barψ γ^μ ∂^νψ - (∂^ν barψ)γ^μψ) - η^{μν} L.
```

The Lorentz/spin current is

```text
S^{ρ μ ν} = (1/4) barψ {γ^ρ, σ^{μν}} ψ,
σ^{μν} = (i/2)[γ^μ, γ^ν].
```

Symbolic gamma algebra confirms `{γ^μ,γ^ν}=2η^{μν}I`, `σ^{μν}=-σ^{νμ}`, and that `M^{ρμν}={γ^ρ,σ^{μν}}` (and hence `S^{ρμν}`) is totally antisymmetric.

## 3. Belinfante improvement

The explicit plane-wave superposition calculation (three free massive plane waves, generic spacetime points) verifies to `~1e-15`:

```text
∂_ρ S^{ρ μ ν} = -(T_can^{μν} - T_can^{νμ}).
```

Therefore

```text
T_B^{μν} := T_can^{μν} + (1/2) ∂_ρ S^{ρ μ ν}
```

is symmetric:

```text
||T_B - T_B^T|| ~ 1e-15,
```

and equals the standard symmetric Dirac tensor

```text
T_B^{μν} = (i/4) barψ [γ^μ ↔∂^ν + γ^ν ↔∂^μ]ψ - η^{μν}L,
```

with difference `~1e-15`. The canonical divergence `∂_μ T_can^{μν}` is zero on-shell (`~3e-15`), and because `S^{ρμν}` is totally antisymmetric the double divergence `∂_μ∂_ρ S^{ρμν}` vanishes identically, so `∂_μ T_B^{μν}=0` as well. The tensors are nonzero (`||T_B|| ≈ 4.3–4.6`), so the checks are not vacuous.

## 4. Holst quartic term and beta dependence

From U-05a, torsion elimination in the Dirac+Holst action gives

```text
L_quartic = (3/16) κ θ(β) J_5^μ J_{5μ},   θ(β)=β²/(1+β²),
```

with derivative order 0. Consequently:

- the interaction contributes only `-η^{μν} L_quartic` (manifestly symmetric) to the canonical stress tensor;
- it does not contribute to the spin current `S^{ρμν}` because no derivatives of the fermion appear;
- the antisymmetric part `T_can^{μν}-T_can^{νμ}` is unchanged, and the improvement operator `(1/2)∂_ρ S^{ρμν}` is unchanged;
- `β` enters only through the overall coefficient `θ(β)` of the symmetric quartic term; the canonical-to-symmetric Belinfante bridge itself is independent of the Barbero–Immirzi parameter.

In the minimal-EC limit `β→∞ (θ=1)` the standard quartic coefficient is recovered; in the strong-Holst limit `β→0 (θ→0)` the quartic interaction vanishes, while the free Dirac bridge remains intact.

## 5. What is resolved and what remains open

**Resolved conditionally (B):**

- Explicit canonical stress, totally antisymmetric spin current, and Belinfante-improved symmetric stress for the flat-space Dirac field.
- Exact identity `∂S = -antisym(T_can)`, symmetry, conservation, and equality with the standard symmetric tensor, verified to machine precision.
- Holst quartic term is lower-order/symmetric in stress and has zero spin-current contribution; β does not alter the bridge operator.

**Still open:**

- Curved-spacetime metric/Hilbert stress variation of the Dirac action (tetrad/vielbein, spin connection, torsion boundary terms) and explicit proof that the Belinfante tensor equals the metric stress in Einstein–Cartan theory.
- Full interacting Noether identity for the quartic axial-current term beyond the derivative-counting/Noether-structure argument; the numerical plane-wave check is for the free field.
- Fluid/Weyssenhoff canonical-to-metric bridge, entropy/spin-density current, complete conservation correspondence (Phase 60/75 gaps).
- Boundary/Nieh–Yan counterterm and junction conditions (U-05c only local bulk/surface decomposition).
- No full EC solution, regular bounce, black-hole interior or observational claim.

## 6. Reproduce

```text
python -B -X utf8 research/v19_u05d_belinfante_bridge/scripts/verify_belinfante_bridge.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v19_u05d_belinfante_bridge/tests
```
