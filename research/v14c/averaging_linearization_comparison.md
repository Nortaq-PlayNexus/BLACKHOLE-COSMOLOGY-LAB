# Averaging versus linearization comparison

## Two orders

A. Linearize the unaveraged spin-fluid equations, then average.

B. Average the equations, then linearize the effective fluid.

## Linear terms

For a linear operator `L`:

```text
<L[S]> = L[<S>] = 0
```

if the average commutes with differentiation and `<S>=0`. In that case A and B agree through first order. The difference is exactly

```text
<L[delta S]> - L[<delta S>].
```

It vanishes only under the commuting-average assumption.

## Quadratic terms

```text
<(S+delta S)^2> = <S^2> + 2<S delta S> + <delta S^2>.
```

To first order, only `2<S delta S>` can contribute; it vanishes when `<delta S>=0`. `<delta S^2>` is second order and does not enter the linear principal symbol. Thus the mean-field source commutes with linearization through first order under the stated ensemble assumptions.

## Covariance components

```text
C_ij = (sigma_s^2/3)h_ij + Pi_ij
trace(Pi) = 0.
```

The trace of `C` fixes `sigma_s^2` and therefore the isotropic `q`. The five traceless components do not change the trace. They can contribute an anisotropic effective stress. They are not shown to produce new acoustic derivative modes in the FLRW block.

## Zero background spin versus polarization

- Zero background spin: the spin-transport velocity coupling is proportional to the background spin and vanishes at linear order.
- Nonzero background polarization: the coupling survives and can change the principal determinant.

## Interchange of limits

The interchange of `spin -> 0` and `wavelength -> 0` is not established. A finite spin-correlation length could compete with the wavelength. This remains a hypothesis to test in a kinetic model.

## Gate E

**CONDITIONAL.** Averaging and linearization commute through first order under a commuting average and zero mean; otherwise their difference is the noncommuting term.
