# Phase 6 — curvature and regularity analysis

## 1. Connection distinction

Two curvature objects must remain separate:

1. the Levi–Civita curvature of the metric;
2. the full Riemann–Cartan curvature of the metric-compatible connection with
   contortion.

The Cartan equation makes torsion algebraically related to spin in minimal
ECSK. It does not make the full Riemann–Cartan curvature equal to the
Levi–Civita curvature, nor does it supply a transported spin field by itself.

No Phase 6 artifact mixes these definitions.

## 2. Initial-slice regularity

Phase 5 uses the local areal gauge `R(t0,r)=r`. Accepted slices obey the
necessary center behavior

```text
U(0)=1,
V(r)=O(r),
rho_r(0)=0,
n_f,r(0)=0,
finite lapse and finite intrinsic three-curvature.
```

The independently checked intrinsic slice scalar is

```text
^(3)R = 2*(1-U^2)/r^2 - 4*D_r(U)/r.
```

The flat reference gives zero. The closed homogeneous reference gives
approximately `^(3)R=6` on the normalized Phase 5 slice. The strong
inhomogeneous trapped slice has finite sampled intrinsic curvature, with
Phase 5 range approximately

```text
6.141460234183871 <= ^(3)R <= 30.900000000000006.
```

These are intrinsic initial-slice statements.

## 3. Four-dimensional invariants

The Phase 5 reports correctly leave four-dimensional Ricci and Kretschmann
scalars unimplemented because they contain missing second-time data. Phase 6
does not infer them from a radial profile.

The following are therefore **NOT IMPLEMENTED**:

* dynamic Levi–Civita Ricci scalar;
* dynamic Levi–Civita Ricci contraction;
* dynamic Levi–Civita Kretschmann scalar;
* Riemann–Cartan curvature invariants;
* torsion/contortion invariant histories;
* center limits of those dynamic invariants.

## 4. Regularity conclusion

The Phase 5 center checks provide a **VERIFIED** regular initial-slice
construction under the reduced closure. They do not show that the center
remains regular during collapse, because no future metric, matter, or spin
state is available.

A finite plotted variable would not, by itself, establish curvature
regularity. Conversely, a coordinate-chart failure would not by itself prove
a physical singularity. Phase 6 makes neither inference.

## 5. Spin effect classification

No dynamic curvature comparison exists between zero-spin and nonzero-spin
inhomogeneous collapse. Therefore:

* spin prevents singularity development: **UNRESOLVED**;
* spin delays singularity development: **UNRESOLVED**;
* spin makes a finite curvature bounce: **NOT TESTED**;
* Riemann–Cartan curvature remains finite: **NOT TESTED**.
