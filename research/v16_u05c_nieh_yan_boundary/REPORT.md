# U-05c report — Nieh–Yan boundary decomposition of the Holst term

**Status:** additive continuation of U-05a/U-05b on branch `research/v16-u05c-nieh-yan-boundary-2026-12-25`.  
**Decision:** **B — local identity and boundary structure established in the stated conventions; global curved-boundary and junction aspects explicit limitations.**  
**Programme status:** U-05 remains PARTIAL/NOT_RESOLVED overall.

## 1. Question

U-05a computed the torsion-eliminated quadratic action on a constant-torsion background and found the universal factor `θ(β)=β²/(1+β²)`. It did not separate the Holst term into a bulk quadratic term and a total derivative, nor determine what changes on a manifold with boundary. U-05c addresses that missing action-level piece.

## 2. Conventions and identity

Use the U-05a conventions:

```text
signature (+---),  ε^{0123}=+1,  ε_{0123}=-1,
T^ρ_{μν} = Γ^ρ_{μν} - Γ^ρ_{νμ},
K_{λμν} = 1/2 (T_{λμν} - T_{μνλ} + T_{νλμ}),
R^ρ_{σ μν} = ∂_μ Γ^ρ_{νσ} - ∂_ν Γ^ρ_{μσ}
             + Γ^ρ_{μλ}Γ^λ_{νσ} - Γ^ρ_{νλ}Γ^λ_{μσ}.
```

On a flat background with coordinate-dependent torsion, direct expansion of the curvature and the Levi-Civita contraction gives the exact local identity

```text
ε^{abcd} R_{abcd}(Γ)
  = -(1/2) ε^{abcd} T^e{}_{ac} T_{ebd} - ∂_c S^c,
S^c := ε^{cabd} T_{abd}.
```

The derivative term comes from the `∂K` part of the curvature:

```text
ε^{abcd} R_{abcd}^{(∂)} = 2 ε^{abcd} ∂_c K_{adb} = -∂_c S^c
```

using the contortion formula. The algebraic remainder is

```text
QT := -(1/2) ε^{abcd} T^e{}_{ac} T_{ebd}.
```

For constant torsion, `∂_c S^c = 0`, so `εR = QT`, exactly the quadratic form used in U-05a. The sign is fixed by `ε^{0123}=+1` and the stated curvature convention; reversing orientation flips both terms consistently.

## 3. Holst density and boundary term

The Holst part of the gravitational density is

```text
L_H = (1/(2β κ16)) ε^{abcd} R_{abcd}(Γ)
    = (1/(2β κ16)) QT - (1/(2β κ16)) ∂_c S^c.
```

- The first term is the algebraic quadratic torsion term responsible for the U-05a `θ` factor in the torsion-eliminated action.
- The second is a total derivative; on a region `M` with boundary `∂M` it contributes the surface term

```text
S_boundary = -(1/(2β κ16)) ∮_{∂M} S^c dΣ_c.
```

- On a closed manifold (`∂M=∅`), or with periodic identification/rapid falloff, this surface term is zero. Therefore the U-05a/U-05b bulk results are unaffected.
- If torsion is varied freely on `∂M`, the variation of the action contains

```text
δS_boundary = -(1/(2β κ16)) ∮_{∂M} δS^c dΣ_c.
```

Stationarity then requires either `δS^c|∂M=0` (a fixed-torsion/essential boundary condition) or a compensating boundary counterterm

```text
S_ct = +(1/(2β κ16)) ∮_{∂M} S^c dΣ_c,
```

whose variation cancels the surface variation. The overall sign depends on the boundary orientation convention; the necessity of a boundary prescription is independent of that sign.
- As `β→0`, `1/β` diverges; the boundary/counterterm prescription becomes essential in the strong-Holst limit, whereas the bulk quadratic source suppression `θ(β)→0` remains.
- On a curved background the same structure is expressed with the densitized Levi-Civita tensor and covariant exterior derivative; the flat-background component identity verifies the local algebraic coefficient but is not a nonperturbative curved-boundary proof.

## 4. Independent verification

`scripts/verify_nieh_yan_boundary.py`:

1. builds a generic degree-2 polynomial torsion field with all 24 independent components coordinate-dependent;
2. differentiates the components symbolically with SymPy and evaluates the full curvature with derivative terms at three generic points;
3. computes `QT`, `S^c`, `∂_c S^c` and checks `εR - (QT - ∂S) = 0`;
4. verifies the constant-torsion limit `εR = QT`;
5. checks the β-decomposition for `β ∈ {0.25, 1, 2, -1, 10}`.

Observed residuals are of order `1e-14` (`NIEH_YAN_RESULTS.json`), with `|∂_c S^c|` nonzero and varying across the test points.

## 5. What is resolved, and what remains

**Resolved conditionally (B):**

- Local decomposition of the Holst scalar into the U-05a quadratic torsion form plus the Nieh–Yan total derivative `-∂_c S^c`.
- Explicit boundary term and the required boundary condition/counterterm for free torsion variation.
- Confirmation that U-05a/U-05b bulk results apply on closed manifolds or fixed-boundary/periodic settings.

**Not resolved / limitations:**

- Global curved-boundary formulation and densitized epsilon/exterior-form proof, plus junction conditions for a finite boundary with metric and torsion matching.
- Whether a particular boundary counterterm is selected by a UV completion, holography or black-hole thermodynamics; no entropy/torsion-charge claim is made.
- The full U-05 programme still lacks a fundamental Weyssenhoff fluid action, micro-average derivation, complete Noether/Belinfante–Rosenfeld bridge and `β` selection.
- U-06, U-07, U-08 remain open.

## 6. Reproduce

```text
python -B -X utf8 research/v16_u05c_nieh_yan_boundary/scripts/verify_nieh_yan_boundary.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v16_u05c_nieh_yan_boundary/tests
```
