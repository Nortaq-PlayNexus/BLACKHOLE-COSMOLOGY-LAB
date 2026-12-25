# Master convention ledger — BLACKHOLE COSMOLOGY LAB

This ledger is authoritative for cross-workspace comparisons in the integration candidate. Individual workspaces state their own conventions; sign/definition translations are required before combining results.

## Bulk Einstein–Cartan conventions (v13–v22, U-05a/U-06a/U-07a)

- Signature: `(+---)`; metric `η = diag(+1,-1,-1,-1)` unless stated.
- `kappa_project = 8*pi*G/c^4` (natural units `c=1`); `kappa16 = 16*pi*G = 2*kappa_project`.
- Levi-Civita tensor: `ε^{0123}=+1`, `ε_{0123}=-1`.
- Torsion: `T^ρ_{μν} = Γ^ρ_{μν} - Γ^ρ_{νμ}`.
- Contortion: `K_{λμν} = 1/2(T_{λμν} - T_{μνλ} + T_{νλμ})`; `Γ = Γ_LC + K`.
- Holst density: `(1/kappa16)[ -R(Γ) + 1/(2β) ε^{μνρσ} R_{μνρσ}(Γ) ]`.
- Holst factor: `θ(β)=β²/(1+β²)`; minimal EC is `β→∞` (`θ→1`); strong Holst is `β→0` (`θ→0`). β sign leaves tested θ-suppressed terms even.
- Weyssenhoff spin invariant: `s² = 1/2 S_{μν}S^{μν}`; minimal EC `q_min = (kappa_project/4)s²`; `q(β)=θ(β)q_min`.
- Baseline micro-average (convention/assumption, not derived): `s² = (hbar c n_f)²/8`, `alpha0 = kappa_project(hbar c)²/32`.
- Weyssenhoff source channel in U-05a: `L_Σ = α_Σ Σ^{ij} U^0 K_{i0j}`, `α_Σ=1/2`; the alternate `K_{ij0}` channel is null. Source-paper printed index order requires translation; flagged ERR-04/ERR-05 and open convention-resolution item.
- Dirac torsion coupling: `η S_μ J^μ`, `η=1/8`; `J^μ = barψ γ^5 γ^μ ψ`; quartic coefficient `(3/16) kappa_project θ J_μJ^μ` in action normalization used in U-05a/U-07a/U-05d.
- Dirac gamma representation: Dirac representation in `(+---)`, `{γ^μ,γ^ν}=2η^{μν}I`, `σ^{μν}=(i/2)[γ^μ,γ^ν]`.
- Fourier convention: `e^{-iωt+i k·x}` or `e^{-ik·x}` as specified per script; sign of `ω`/`k` terms checked in each script.

## Phase III planar junction conventions

- Signature: `(-,+,+,+)` (differs from bulk); Gaussian normal `z`, metric `-f(z)dt²+dx²+dy²+dz²`.
- Normal `n_μ = δ_μ^z`; connection jump `[Γ^ρ_{μν}]`.
- Distributional curvature: `R^ρ_{σ μν}^δ = δ(z)(n_μ[Γ^ρ_{νσ}] - n_ν[Γ^ρ_{μσ}])`.
- Finite torsion jump `ΔT^z_{xy}`; contortion from same lower formula with `(-,+,+,+)` metric.
- Any comparison to bulk `(+---)` formulas must flip metric/sign conventions and re-derive; not done yet.

## Version/naming axes

- Zenodo release versions: `13.0.0`, `14.0.0` published; `15.0.0` integration candidate not published.
- Git research branch/workspace labels `v14_u05_...`–`v23_frontier_phase_III` are research iteration labels, not Zenodo semantic versions. Do not confuse workspace `v14_*` with release `14.0.0`.
