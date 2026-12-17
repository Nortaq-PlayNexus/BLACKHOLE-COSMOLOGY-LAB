# Phase 7 — spin transport derivation

## 1. Tensor equation

Let

```text
J_ab := nabla_c (u^c S_ab),
u^a u_a = 1,
S_ab u^b = 0,
S_ab = -S_ba.
```

BHL Eq. (29) can be written

```text
J_ab = 2 u^c u_[a J_|c|b]                       (1)
```

where the antisymmetrization includes the factor `1/2`. This equation is
quoted in the BHL notation; all conclusions below use only its projected
content.

Define the spatial projector `P^a_b=delta^a_b-u^a u_b` and the expansion
`Theta=nabla_a u^a`. Projecting both free indices of (1) gives

```text
P_a^c P_b^d J_cd = 0.                            (2)
```

Since

```text
J_cd = u^e nabla_e S_cd + Theta*S_cd,             (3)
```

the spatial spin bivector obeys

```text
P_a^c P_b^d u^e nabla_e S_cd + Theta*S_ab = 0.    (4)
```

Equation (4) is the density-level transport law used in this phase. It says
that the spatial spin bivector is carried by the fluid flow and diluted by
the volume expansion. It does not introduce a radial spin-diffusion current.

## 2. Magnitude and number density

Metric compatibility and the Frenkel condition give

```text
D_u(s^2) = -2 Theta*s^2,
s^2 = (1/2) S_ab S^ab.                             (5)
```

For a separately conserved particle/fermion current

```text
N^a = n_f u^a,
nabla_a N^a = 0,
```

one has

```text
D_u(n_f) = -Theta*n_f.                              (6)
```

Therefore

```text
D_u(s^2/n_f^2) = 0.                                (7)
```

The selected value `s^2/n_f^2=(hbar*c)^2/8` is consistent along each
worldline if it is imposed on the initial data. This is a transport result,
not an independent derivation of the microscopic value.

With `q=alpha*n_f^2`, `alpha=kappa*(hbar*c)^2/32`,

```text
D_u(q) + 2 Theta*q = 0.                             (8)
```

The scalar energy identity used in the earlier phases follows if the raw
perfect-fluid energy equation is also imposed:

```text
D_u(rho) + (rho+p)Theta = 0
  => D_u(rho-q) + (rho+p-2q)Theta = 0.              (9)
```

## 3. Orientation transport

Write the spin bivector as a spatial spin vector in the rest space,

```text
S^a = (1/2) eta^a_bc S^bc,
S_ab = -eta_abc S^c.
```

For a nonzero magnitude, `hat S_ab=S_ab/s` satisfies the projected
transport equation

```text
P_a^c P_b^d D_u(hat S_cd) = 0.                     (10)
```

Thus the orientation is parallel transported in the projected sense for
this ideal Weyssenhoff equation. In a chosen rotating spatial triad its
components can rotate because the triad rotates; that is not physical
polarization generation by itself.

Equation (10) does **not** prove that a microscopic ensemble remains
isotropic in every possible model. It assumes:

1. every member has the same macroscopic four-velocity `u^a`;
2. the density-level transport equation applies to every member;
3. averaging commutes with `D_u` and with the spatial projection;
4. there is no collision, spin torque, polarization source, or diffusion
   term omitted from (1).

## 4. Correlation transport

Define the local second moment

```text
C_abcd := <S_ab S_cd>.
```

Under the four assumptions above, multiplying (4) by a second spin and
averaging gives

```text
P_a^e P_b^f P_c^g P_d^h D_u C_efgh
  + 2 Theta*C_abcd = 0.                             (11)
```

The isotropic tensor

```text
C_abcd = (s^2/3)
          (h_ac h_bd - h_ad h_bc)                  (12)
```

obeys (11), because its coefficient has the transport law (5) and the
projected derivative of `h_ab` vanishes. Consequently:

> **Conditional preservation result.** An initially isotropic, zero-mean
> second moment remains isotropic along a common ideal Weyssenhoff flow when
> the ensemble average commutes with transport and no spin source or
> boundary inflow is present.

This is stronger than the Phase 6 status, but its hypotheses are now
explicit. It is not a theorem about an unspecified random-spin medium.

## 5. Boundary flux

The particle and density-level spin currents are

```text
N^a       = n_f u^a,
J^a_bc    = u^a S_bc.
```

For a material timelike boundary with normal `b_a` satisfying `u^a b_a=0`,

```text
N^a b_a = 0,
J^a_bc b_a = 0,                                    (13)
```

so the material boundary carries no number or spin current through it. This
is a valid conditional boundary model.

For a non-comoving boundary, (13) is not automatic. One must prescribe an
incoming distribution or a no-flux/reflecting rule. At a vacuum exterior,
the torsion source must vanish outside; a jump in spin/torsion can require a
surface spin source under the chosen Einstein–Cartan junction formalism.
The phase therefore does not claim a vacuum match without those data.

## 6. Transport conclusion

| Claim | Status |
|---|---|
| `D_u(s^2)+2 Theta*s^2=0` for the displayed ideal tensor equation | **DERIVED** |
| `D_u(q)+2 Theta*q=0` from number conservation | **DERIVED** |
| Initial isotropic correlation remains isotropic under the four stated hypotheses | **CONDITIONAL-GO** |
| Spherical symmetry alone preserves isotropy | **NO-GO** |
| A boundary cannot inject polarization | **UNRESOLVED without boundary data** |
| The result closes every generic Weyssenhoff action or kinetic model | **NO-GO** |

