# Phase 16: variational spin-fluid action

## Research question

Can a complete, consistent variational spin-fluid formulation be derived that produces the spin current, transport equation and derivative stress used by the project?

## Established identities

For a matter Lagrangian `L_m(e^a_mu, C^a_bc, matter fields)`:

```text
spin current:      s_a^{bc} = 2*delta L_m/delta C^a_bc / sqrt(-g)
metric stress:      T_a^mu = delta L_m/delta e^a_mu / sqrt(-g)
Cartan equation:    torsion = (kappa/2)*spin
conservation:       diffeomorphism and local Lorentz identities of L_m
```

After algebraic torsion elimination, the metric equation has the form

```text
G_ab[LC] = kappa*(T_ab+U_ab[s]).
```

These identities are standard. They do not supply `L_m`.

## What the accessible sources provide

- BHL arXiv:0706.2367v2: the effective stress Eq. (24) and spin transport Eq. (29), attributed in part to Obukhov-Korotky.
- Poplawski sources: the random-spin average `s^2=(hbar*c*n_f)^2/8` and the two spin-fluid branches.
- The 2022 Weyssenhoff PN paper: EC conservation equations.

## What is missing

A complete `L_m` with:

- independent variables `(n_f, u^a, S_ab, thermodynamic variables)`;
- Lagrange multipliers for `u^2=1` and the Frenkel condition;
- a kinetic or constraint term whose variation gives the projected transport equation;
- a derivation of the energy-momentum tensor, including the derivative spin terms;
- a thermodynamic closure;
- boundary and junction data.

Obukhov-Korotky (1987) and Ray-Smalley (1983/1987) full texts were not accessible. No equation is claimed from them.

## Result: UNRESOLVED

No complete action was reconstructed. No term was invented to force the known equations. The precise missing input is a primary variational Weyssenhoff formulation with the complete field content and equations of motion.

## Next decisive step

Obtain that full text or an equivalent primary source; then reproduce its action and variations before comparing with the project.
