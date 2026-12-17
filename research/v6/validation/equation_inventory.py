"""Machine-readable Phase 6 equation inventory and closure decision."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def inventory() -> dict[str, Any]:
    return {
        "inventory_id": "V6-EQ-001",
        "model": (
            "Random-spin/Weyssenhoff Einstein-Cartan fluid with the "
            "Phase 5 negative-both convention"
        ),
        "conventions": {
            "signature": "+---",
            "curvature": (
                "R^rho_sigma_mu_nu = d_mu Gamma^rho_nu_sigma - "
                "d_nu Gamma^rho_mu_sigma + Gamma Gamma - Gamma Gamma"
            ),
            "units": "G=c=hbar=1 in normalized demonstrations",
            "kappa": "8*pi*G/c^4",
            "spin_squared": "s^2=(hbar*c*n_f)^2/8",
            "spin_correction": "q=kappa*(hbar*c)^2*n_f^2/32=kappa*s^2/4",
            "effective_source": (
                "rho_eff=rho-q; p_eff=p-q only under the C1 local "
                "isotropic-average closure"
            ),
        },
        "equations": [
            {
                "id": "EC-01",
                "name": "Cartan algebraic torsion equation",
                "form": (
                    "S^j_(ik)-S_i*delta^j_k+S_k*delta^j_i="
                    "-(kappa/2)*s^j_(ik)"
                ),
                "source": (
                    "Poplawski 2012, arXiv:1111.4595v2, Eq. (1); "
                    "Poplawski 2016, arXiv:1410.3881v2, Sec. 2"
                ),
                "status": "ESTABLISHED",
                "evidence": "quoted source; algebraic elimination is direct",
            },
            {
                "id": "EC-02",
                "name": "Torsion-eliminated metric equation",
                "form": "G_LC=kappa*(T+U_spin)",
                "source": (
                    "Poplawski 2012, arXiv:1111.4595v2, Eq. (2)"
                ),
                "status": "ESTABLISHED",
                "evidence": "quoted source plus algebraic transformation",
            },
            {
                "id": "W-01",
                "name": "Weyssenhoff ansatz and Frenkel condition",
                "form": (
                    "s_(ijk)=s_(ij)*u_k; s_(ij)*u^j=0; "
                    "s^2=(1/2)*s_(ij)*s^ij"
                ),
                "source": (
                    "Poplawski 2012, arXiv:1111.4595v2, text after Eq. (10); "
                    "Brechet, Hobson & Lasenby 2007, arXiv:0706.2367v1, "
                    "Eqs. (18)-(22)"
                ),
                "status": "ESTABLISHED_AS_ANSATZ",
                "evidence": "quoted source",
            },
            {
                "id": "W-02",
                "name": "Derivative spin contribution to effective stress",
                "form": (
                    "T^s_mn=(rho_s+p_s)u_m u_n-p_s g_mn"
                    "-2*(g^rl+u^r u^l)*nabla_r[u_(m S_n)l]"
                ),
                "source": (
                    "Brechet, Hobson & Lasenby 2007, arXiv:0706.2367v1, "
                    "Eq. (24)"
                ),
                "status": "ESTABLISHED_BUT_NOT_REDUCED",
                "evidence": "quoted source; exposes flux/anisotropic terms",
            },
            {
                "id": "W-03",
                "name": "Spin transport equation",
                "form": (
                    "nabla_l(u^l S_mn)="
                    "2*u^r*u_[m*nabla_|l|(u^l S_{r|n]})"
                ),
                "source": (
                    "Brechet, Hobson & Lasenby 2007, arXiv:0706.2367v1, "
                    "Eq. (29)"
                ),
                "status": "ESTABLISHED_FOR_THAT_VARIATIONAL_MODEL",
                "evidence": (
                    "quoted source; compatibility with the Phase 5 C1 "
                    "ensemble is unresolved"
                ),
            },
            {
                "id": "W-04",
                "name": "Audited random-spin scalar reduction",
                "form": (
                    "rho_eff=rho-q; p_eff=p-q; "
                    "q=kappa*(hbar*c)^2*n_f^2/32"
                ),
                "source": (
                    "Poplawski 2012, arXiv:1111.4595v2, text after Eq. (10); "
                    "Poplawski 2016, arXiv:1410.3881v2, Sec. 3 Eqs. (4)-(9); "
                    "Phase 3 report 02"
                ),
                "status": "ESTABLISHED_FOR_SELECTED_HOMOGENEOUS_REDUCTION",
                "evidence": (
                    "quoted source and independently reproduced; "
                    "inhomogeneous spacetime closure is conditional"
                ),
            },
            {
                "id": "G-01",
                "name": "General spherical Levi-Civita Einstein equations",
                "form": "Phase 5 G^t_t, G^r_r, G^theta_theta, G^t_r formulas",
                "source": (
                    "Phase 5 independent_spherical_derivation.py and "
                    "research/v6/validation/independent_covariant_audit.py"
                ),
                "status": "INDEPENDENTLY_VERIFIED",
                "evidence": "direct SymPy Christoffel/Ricci construction",
            },
            {
                "id": "G-02",
                "name": "Anisotropic diagonal-source conservation",
                "form": (
                    "D_t rho+(rho+p_r)H_r+2(rho+p_t)H_perp=0; "
                    "D_r p_r+(rho+p_r)a_r+2(p_r-p_t)U/R=0"
                ),
                "source": (
                    "Phase 5 independent_spherical_derivation.py; "
                    "independently reconstructed in V6-VAL-001"
                ),
                "status": "INDEPENDENTLY_VERIFIED",
                "evidence": "direct divergence expansion",
            },
            {
                "id": "C-01",
                "name": "Scalar C1 matter conservation identity",
                "form": (
                    "D_t n_f=-n_f*Theta; D_t rho=-(rho+p)*Theta; "
                    "D_t q=-2*q*Theta"
                ),
                "source": (
                    "Phase 5 report 02; scalar consequence of the selected "
                    "number/energy assumptions"
                ),
                "status": "CONDITIONAL",
                "evidence": (
                    "symbolically verified, but does not transport the spin "
                    "two-form or its correlations"
                ),
            },
            {
                "id": "C-02",
                "name": "Closed inhomogeneous Weyssenhoff matter evolution",
                "form": (
                    "evolution of spin orientation/correlation, radial and "
                    "tangential stresses, heat flux, and boundary flux"
                ),
                "source": (
                    "No source-backed Phase 6 closure selected; Brechet 2007 "
                    "supplies a different full spin-fluid system"
                ),
                "status": "UNRESOLVED",
                "evidence": "required for a defensible PDE principal symbol",
            },
            {
                "id": "IVP-01",
                "name": "Einstein-Cartan geometric Cauchy problem",
                "form": (
                    "n+1 constraints/evolution under generalized harmonic "
                    "gauge with prescribed sufficiently regular matter"
                ),
                "source": (
                    "Luz & Mena 2025, arXiv:2505.22590v1, Secs. 4-5"
                ),
                "status": "SUPPORTED_WITH_SCOPE_LIMIT",
                "evidence": (
                    "the source proves geometric local well-posedness; it "
                    "does not supply the selected Weyssenhoff matter closure"
                ),
            },
            {
                "id": "IVP-02",
                "name": "Selected radial matter principal symbol",
                "form": "coupled EC/Weyssenhoff characteristic system",
                "source": "No completed derivation in Phase 6",
                "status": "UNRESOLVED",
                "evidence": (
                    "effective equation of state, flux, spin transport, and "
                    "boundary variables are not jointly fixed"
                ),
            },
        ],
        "constraints": [
            {
                "name": "Hamiltonian",
                "status": "ESTABLISHED_FOR_PHASE5_SLICE",
                "future_propagation": "UNRESOLVED_WITHOUT_CLOSED_MATTER_SYSTEM",
            },
            {
                "name": "radial momentum",
                "status": "ESTABLISHED_FOR_PHASE5_DIAGONAL_C1_SLICE",
                "future_propagation": "UNRESOLVED",
            },
            {
                "name": "spin transport compatibility",
                "status": "UNRESOLVED",
                "future_propagation": "UNRESOLVED",
            },
            {
                "name": "outer boundary/junction",
                "status": "UNRESOLVED",
                "future_propagation": "UNRESOLVED",
            },
        ],
        "closure_deficit": [
            "No action-level or kinetic prescription preserves the C1 random-spin average under radial evolution.",
            "The derivative spin term has not been shown to vanish after spacetime averaging.",
            "Radial/tangential effective stresses and heat flux are not independently supplied.",
            "The spin transport equation is not reduced to the scalar n_f law with proved consistency.",
            "No compatible outer boundary or Riemann-Cartan junction data are selected.",
            "No principal symbol or characteristic-speed calculation exists for the selected matter system.",
        ],
        "decision": {
            "gate": "SCIENTIFIC_EQUATION_AND_WELL_POSEDNESS_GATE",
            "decision": "NO-GO",
            "solver_authorized": False,
            "reason": (
                "A scalar initial-slice closure is verified, but the "
                "covariant inhomogeneous Weyssenhoff matter equations and "
                "their well-posed radial initial-value formulation remain "
                "unresolved."
            ),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(inventory(), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"output": str(args.output), "decision": "NO-GO"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
