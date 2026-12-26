# Workstream B — Symbolic proof of U-06a contortion cancellation

Branch `research/v27-cartan-cancellation-proof` (from integration commit `abdef3d`). Additive workspace; no previous research modified.

## Theorem (rest-frame conditional proof)

Using the exact rational U-05a torsion operator `A(β) = −M_R + (1/(2β))M_E`, general rest-frame Frenkel spin `(S12,S13,S23)` and symbolic `β ≠ 0`, solving the 24-component Cartan system symbolically and constructing `K^ρ_{μν}` gives identically

```text
K^λ_{λ0} = 0,
Δ_{μν} = K^λ_{λ0} S_{μν} − K^ρ_{0μ} S_{ρν} − K^ρ_{0ν} S_{μρ} = 0
```

for all 16 components. This upgrades U-06a from numerical evidence to a symbolic proof in the fluid rest frame for arbitrary spatial spin and general β.

## Scope and limitations

- Signature `(+---)`; rest frame `U=(1,0,0,0)`, `S^{0i}=0`; source channel `K_{i0j}`; `β ≠ 0`.
- Lorentz covariance under arbitrary boosts and covariance of the complete U-05a source coupling remain open (boosted numerical tests in U-06a are consistent but not a proof); `β=0` exceptional limit not included.
- No non-ideal transport, derivative-stress or nonlinear constraint claim.

## Files / reproduce

- `scripts/proof_cartan_cancellation.py`
- `tests/test_cartan_cancellation_proof.py`
- `validation/CARTAN_CANCELLATION_PROOF.json`
- `validation/pytest_cartan_cancellation.log`

```text
python -B -X utf8 research/v27_cartan_cancellation_proof/scripts/proof_cartan_cancellation.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v27_cartan_cancellation_proof/tests
```
