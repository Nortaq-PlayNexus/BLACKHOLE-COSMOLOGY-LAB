# CORRECTION — v26 initial counterexample retracted

**Status: initial v26 counterexample was an implementation/sign error.**

The original v26 script solved the interacting ψ equation with `rhs_dbar = -m*bar - src_bar`; the correct Euler–Lagrange equation (from `L=(i/2)(barψγ∂ψ−(∂barψ)γψ)−m barψψ+λJ₅²`) is

```text
i (∂_μ barψ) γ^μ + m barψ − ∂L_int/∂ψ = 0
=> B dbar = src_bar − m bar.
```

With the wrong sign, the computed fields did not satisfy the full interacting EOM and produced a spurious nonzero residual `R`. After correcting the sign:

- EOM residuals `<1e-12`;
- `R^{μν}=∂ρS^{ρμν}+(T_can^{μν}−T_can^{νμ})=0` to `~1e-14` for `λ=0, 0.1, 1.0`.

**Corrected conclusion:** the quartic term has no direct spin-current contribution (no derivatives of fermions) and adds only the symmetric `−η^{μν}L_int` term to canonical stress; the flat-space free-field Belinfante identity extends on-shell to the interacting quartic theory. No interaction-dependent improvement term is required in this flat-space canonical construction. Curved-spacetime Hilbert-stress equivalence and non-flat Noether/constraint identities remain open.

The original failed result is preserved in Git history and in `ERR-04`/`ERR-13`; it must not be cited as a physical counterexample. Earlier Phase V off-shell test remains valid: the identity is on-shell only for arbitrary off-shell jets.
