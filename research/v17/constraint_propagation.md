# Constraint propagation

## Constraints to propagate

- Frenkel: `S_ab u^b=0`.
- Particle number: `nabla_a(n_f u^a)=0`.
- Matter energy-momentum conservation.
- Einstein-Cartan Hamiltonian and momentum constraints.
- Spin transport constraints.
- 1+3 kinematic constraints of Pasmatsiou et al. Eqs. (65)-(67).

## Results

| Constraint | Status |
|---|---|
| Number conservation | assumed and used; conditional |
| Effective energy conservation | holds only for `q proportional to n^2` under the declared closure |
| Frenkel under acceleration | **UNRESOLVED**: derivative contains `S_ab A^b` |
| EC Hamiltonian/momentum constraints | initial data pass in Phase 5; propagation not established |
| Spin transport constraints | no complete variational spin current |
| 1+3 kinematic constraints | published; not independently rederived here |

## Required assumptions for preservation

- A supplementary condition that fixes `S_ab u^b=0` after evolution.
- A spin transport equation consistent with that condition.
- A gauge-fixed gravitational evolution.
- Regular initial data satisfying the Hamiltonian and momentum constraints.

These are not all established.
