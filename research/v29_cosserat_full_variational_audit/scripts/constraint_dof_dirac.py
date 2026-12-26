"""C22: Dirac--Bergmann analysis of the spin--triad sector.

Reduced local SO(3) orientation coordinates q^a (a=1..3), spin components
x=(S12,S13,S23), and canonical momenta p_q, p_x.  With
    L_rot = 1/2 S^{ij} Omega_ij - H(x)
the velocities enter only linearly through qdot:
    L_rot = x^T V(q) qdot - H(x),
    pi_a = dL/dqdot^a = (V(q)^T x)_a.
Primary constraints:
    chi_a = p_qa - pi_a(q,x) ~ 0,   phi_a = p_xa ~ 0.
This script checks the 6x6 Poisson-bracket matrix rank, absence of secondary
constraints and DOF count at generic rotations.  Full fluid+gravity constraint
closure is explicitly outside this reduced test.

Run: python -B -X utf8 scripts/constraint_dof_dirac.py
"""
from __future__ import annotations

import datetime
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def Rz(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])


def Ry(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, 0.0, s], [0.0, 1.0, 0.0], [-s, 0.0, c]])


def R_euler(q):
    a, b, c = q
    return Rz(a) @ Ry(b) @ Rz(c)


def omega_components(R, dR):
    Om = -(R.T @ dR)
    # antisymmetric part; return (Omega12,Omega13,Omega23)
    return np.array([0.5 * (Om[0, 1] - Om[1, 0]), 0.5 * (Om[0, 2] - Om[2, 0]), 0.5 * (Om[1, 2] - Om[2, 1])])


def V_matrix(q, eps=1e-6):
    """V[a,b] = Omega_a for qdot=e_b, where a=(12,13,23)."""
    V = np.zeros((3, 3))
    for b in range(3):
        qp = np.array(q, float).copy()
        qm = np.array(q, float).copy()
        qp[b] += eps
        qm[b] -= eps
        Rp, Rm = R_euler(qp), R_euler(qm)
        dR = (Rp - Rm) / (2 * eps)
        V[:, b] = omega_components(R_euler(q), dR)
    return V


def constraint_analysis(q, H_hess=None):
    V = V_matrix(q)
    detV = float(np.linalg.det(V))
    # pi_b = sum_c x_c V[c,b] => pi = V^T x; M[a,b]=d pi_a/d x_b = V[b,a]
    M = V.T
    # 6x6 PB matrix in order (chi_1..3, phi_1..3) for {.,.}
    # {chi_a,chi_b}=0; {phi_a,phi_b}=0; {chi_a,phi_b}=-M[a,b]? sign irrelevant to rank
    PB = np.zeros((6, 6))
    PB[:3, 3:] = -M
    PB[3:, :3] = M.T
    rank = int(np.linalg.matrix_rank(PB, tol=1e-9))
    sv = np.linalg.svd(PB, compute_uv=False)
    # No secondary constraints if M invertible; consistency fixes multipliers.
    dof_phase = 12 - rank
    dof = dof_phase / 2.0
    return {
        "q": [float(z) for z in q],
        "V_determinant": detV,
        "V_invertible": bool(abs(detV) > 1e-8),
        "M_invertible": bool(abs(np.linalg.det(M)) > 1e-8),
        "PB_matrix_rank": rank,
        "PB_matrix_nullity": int(6 - rank),
        "PB_singular_values": [float(z) for z in sv],
        "second_class_constraints": rank,
        "first_class_constraints": int(6 - rank),
        "phase_space_dim": 12,
        "reduced_phase_space_dim": dof_phase,
        "physical_dof": float(dof),
        "secondary_constraints": 0 if rank == 6 else None,
    }


def run():
    # Generic orientation point (avoid Euler coordinate singularity sin(beta)=0)
    rows = []
    for q in ([0.3, 1.1, -0.4], [1.2, 0.7, 2.0], [-0.8, 1.4, 0.2]):
        rows.append(constraint_analysis(q))

    # Orthonormality constraint Jacobian for three 3D spatial triad vectors:
    # 9 components, 6 independent constraints e_i.e_j=-delta_ij, leaving 3 rotations.
    rng = np.random.default_rng(20261230)
    A = rng.normal(size=(3, 3))
    Q, _ = np.linalg.qr(A)
    # e_i as columns Q; constraint C_ab=e_a.e_b+delta_ab. Variation de_i = Q dX.
    # Jacobian wrt dX (9 components packed row-major) is 6x9.
    J = np.zeros((6, 9))
    pairs = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
    for row, (i, j) in enumerate(pairs):
        # C_ij=e_i.e_j+delta; for i!=j symmetric offdiag considered once
        # derivative wrt e_k components: for C_ii, 2 e_i.de_i; for C_ij, e_j.de_i+e_i.de_j
        for k in range(3):
            for comp in range(3):
                col = k * 3 + comp
                if i == j:
                    if k == i:
                        J[row, col] = 2.0 * Q[comp, i]
                else:
                    if k == i:
                        J[row, col] = Q[comp, j]
                    elif k == j:
                        J[row, col] = Q[comp, i]
    rank_orth = int(np.linalg.matrix_rank(J))
    null_orth = 9 - rank_orth

    # Also check what happens for H=0: constraints unchanged, multipliers=0;
    # Dirac-Bergmann still second-class but flow is zero.
    zero_hamiltonian = {
        "constraints_same": True,
        "PB_rank": rows[0]["PB_matrix_rank"],
        "first_class_constraints": rows[0]["first_class_constraints"],
        "dynamics": "H=0 gives zero Hamiltonian flow; the constrained phase space is still 6-dimensional with second-class brackets, but q and x do not evolve. This is a degenerate pure-boundary/static case, not a gauge symmetry in the Dirac-Bergmann classification.",
    }

    # Full coupled theory is not counted here.
    full_count_status = {
        "status": "OPEN",
        "reason": "Candidate lacks complete fluid current/gravity action and canonical analysis; u^mu, n, J^mu, lapse/shift and Lorentz connection constraints are not closed in the present audit.",
        "not_inferred_from_field_number": True,
    }

    result = {
        "experiment": "V29_C22_CONSTRAINT_DOF",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "reduced_system": {
            "variables": "q^a (SO(3) material orientation, 3), x^a=(S12,S13,S23) (3), canonical momenta p_q (3), p_x (3)",
            "Lagrangian": "L_rot = 1/2 S^{ij}Omega_ij(q,qdot) - H(x) = x^T V(q) qdot - H(x)",
            "primary_constraints": "chi_a=p_qa-pi_a(q,x)~0 (3), phi_a=p_xa~0 (3)",
            "PB_nonzero": "{chi_a,phi_b} = -d pi_a/dx_b = -V[b,a] (invertible at generic orientation)",
            "secondary_constraints": "none when V is invertible",
            "H_hessian_note": "Hessian of H does not enter the constraint rank; it enters stability of the reduced flow (see stability_hyperbolicity.py).",
        },
        "rows": rows,
        "orthonormality_constraint_count": {
            "unconstrained_triad_components": 9,
            "independent_orthonormality_constraints": 6,
            "constraint_jacobian_rank": rank_orth,
            "nullspace_rotational_dimension": null_orth,
            "conclusion": "Solving orthonormality leaves three rotational orientation coordinates q^a, used in the reduced analysis.",
        },
        "H_zero_degenerate_case": zero_hamiltonian,
        "full_coupled_theory": full_count_status,
        "summary": {
            "status": "PASS" if all(r["PB_matrix_rank"] == 6 and r["first_class_constraints"] == 0 and r["physical_dof"] == 3.0 for r in rows) and rank_orth == 6 and null_orth == 3 else "FAIL",
            "finding": "In the reduced spin-triad sector all six primary constraints are second-class (PB matrix full rank 6), with no first-class constraints and no secondary constraints. The reduced phase space is 12-6=6 dimensional, i.e. 3 canonical degrees of freedom: the material orientation has physical canonical momenta conjugate to it, not a hidden local SO(3) gauge redundancy. The full matter+gravity DOF count is OPEN and is not inferred from the number of fields.",
            "reduced_physical_dof": 3.0,
            "unphysical_rotational_gauge_modes_in_reduced_sector": 0,
            "caveat": "The three rotational modes are physical microstructure modes of the Cosserat construction. If the intended fundamental theory is Dirac/spin-1/2 matter with fixed spin magnitude, additional microphysical constraints would be needed and are not present; generic H(S) allows continuous spin magnitude and orientation.",
        },
        "limitations": [
            "Reduced local SO(3) analysis at fixed flat background and fixed fluid velocity u; Euler-angle coordinate singularity at sin(beta)=0 avoided by testing generic orientations.",
            "Full coupled fluid+gravity+connection Dirac-Bergmann constraint closure, first-class diffeomorphism/Lorentz constraints and physical DOF count are not performed.",
            "No claim is made that the three rotational modes are observationally distinguishable; that requires coupling to gravity/other matter and a constitutive closure.",
        ],
    }
    val = ROOT / "validation"
    val.mkdir(parents=True, exist_ok=True)
    (val / "CONSTRAINT_DOF.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(result["summary"], indent=1, ensure_ascii=False))
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    run()
