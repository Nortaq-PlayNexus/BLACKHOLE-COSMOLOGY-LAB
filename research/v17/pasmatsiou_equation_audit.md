# Pasmatsiou-Tsagas-Barrow equation audit

Source: *Kinematics of Einstein-Cartan universes*, full PDF, SHA-256 `267866944a6871291e1af815d3e5ae1b039942bb5da9607229b83935e5390233`.

## Inspected equations and pages

- General 1+3 kinematics: Eqs. (39) Raychaudhuri, (42) shear propagation, (43) vorticity propagation, (48)-(50) constraints (pp. 12-15).
- Einstein-Cartan field equations: Eqs. (51)-(53), (57)-(59) (pp. 15-16).
- EC kinematics: Raychaudhuri Eq. (62), shear Eq. (63), vorticity Eq. (64), scalar/vector/tensor constraints Eqs. (65)-(67) (pp. 16-17).

## Conventions

The paper works with the canonical spin tensor `s_abc`, spin vector `s_a = s_b^b_a`. It notes that Ref. [15] uses `(+---)` while the paper's own convention is discussed in its footnote 8; transformation rules are given in Eqs. (54)-(56). No convention is silently copied.

## Independent reproduction status

The complete set of 1+3 identities was **not** independently rederived in this phase. The equations were inspected and their structure compared with the project's EC conservation equations. The spin-vector inner products `s^a u_a` and `s^a A_a` appear explicitly in the Raychaudhuri equation.

**Classification: ESTABLISHED LITERATURE INSPECTED; not yet independently reproduced.**

## Key observation

For Frenkel spin, `s^a u_a=0`, but `s^a A_a` need not vanish. The acceleration couples to spin orientation even when the spin vector is spacelike. This is consistent with the distinction between spin magnitude and orientation.
