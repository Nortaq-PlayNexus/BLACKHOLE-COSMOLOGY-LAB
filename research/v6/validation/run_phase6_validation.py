"""Run all Phase 6 scientific-gate validations and write reproducible artifacts.

There is intentionally no time-evolution runner.  This command produces
equation-audit, initial-slice-reproduction, gate, experiment-status, and hash
artifacts documenting why the dynamical experiments are blocked.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import platform
import sys
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from research.v6.validation.equation_inventory import inventory  # noqa: E402
from research.v6.validation.independent_covariant_audit import (  # noqa: E402
    audit,
)
from research.v6.validation.reproduce_phase5_initial_data import (  # noqa: E402
    reproduce,
)


EXPERIMENTS: tuple[dict[str, Any], ...] = (
    {
        "experiment_id": "V6-EXP-001",
        "name": "Zero-spin GR collapse",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "NOT TESTED",
        "reason": "No radial evolution system was authorized.",
    },
    {
        "experiment_id": "V6-EXP-002",
        "name": "Homogeneous EC limit",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "SUPPORTED_BY_PHASE4_ONLY",
        "reason": (
            "The Phase 4 homogeneous ODE is preserved, but no Phase 6 "
            "evolution solver exists to reproduce it."
        ),
    },
    {
        "experiment_id": "V6-EXP-003",
        "name": "Inhomogeneous zero-spin limit",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "NOT TESTED",
        "reason": "No radial time integrator was authorized.",
    },
    {
        "experiment_id": "V6-EXP-004",
        "name": "Inhomogeneous spin-fluid collapse",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "NOT TESTED",
        "reason": "Full spin-current and stress closure is unresolved.",
    },
    {
        "experiment_id": "V6-EXP-005",
        "name": "Trapped-region evolution",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "INITIAL_SLICE_ONLY",
        "reason": "Phase 5 trapped samples have no time trajectory.",
    },
    {
        "experiment_id": "V6-EXP-006",
        "name": "Central regularity",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "INITIAL_SLICE_ONLY",
        "reason": "Dynamic center monitoring requires an evolution system.",
    },
    {
        "experiment_id": "V6-EXP-007",
        "name": "Curvature diagnostics",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "INITIAL_3_CURVATURE_ONLY",
        "reason": "Four-dimensional LC/RC curvature histories are unavailable.",
    },
    {
        "experiment_id": "V6-EXP-008",
        "name": "Spin sensitivity",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "NOT TESTED",
        "reason": "A parameter sweep without a closed matter system would be invalid.",
    },
    {
        "experiment_id": "V6-EXP-009",
        "name": "Turning-point investigation",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "ALGEBRAIC_CONDITION_ONLY",
        "reason": "No dynamical turning point was computed.",
    },
    {
        "experiment_id": "V6-EXP-010",
        "name": "Post-turning-point evolution",
        "status": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
        "validation": "NOT TESTED",
        "reason": "No validated turning point or time evolution exists.",
    },
)


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def source_register() -> dict[str, Any]:
    return {
        "register_id": "V6-SRC-001",
        "inspection_scope": (
            "Sources used to separate established ECSK equations from the "
            "unresolved inhomogeneous Weyssenhoff closure."
        ),
        "sources": [
            {
                "id": "S1",
                "citation": (
                    "N. Popławski, Nonsingular, Big-Bounce Cosmology from "
                    "Spinor-Torsion Coupling, arXiv:1111.4595v2 (2012)"
                ),
                "url": "https://arxiv.org/html/1111.4595v2",
                "references": "Eqs. (1)-(2), text after Eq. (10), Eqs. (11)-(14)",
                "role": (
                    "Cartan equation, algebraic torsion elimination, and "
                    "separate spin-fluid/Dirac reductions"
                ),
                "project_disposition": (
                    "The random-spin/Weyssenhoff branch is selected; the "
                    "Dirac branch is not mixed into it."
                ),
            },
            {
                "id": "S2",
                "citation": (
                    "N. Popławski, Cosmology with Torsion: An Alternative "
                    "to Cosmic Inflation, arXiv:1410.3881v2 (2016)"
                ),
                "url": "https://arxiv.org/html/1410.3881v2",
                "references": "Sec. 2 Eqs. (1)-(3); Sec. 3 Eqs. (4)-(9); Sec. 4 Eqs. (10)-(12)",
                "role": (
                    "Selected random-spin fluid effective source and "
                    "Frenkel/Weyssenhoff assumptions"
                ),
                "project_disposition": "Audited Phase 3-5 convention authority.",
            },
            {
                "id": "S3",
                "citation": (
                    "S. D. Brechet, M. P. Hobson & A. N. Lasenby, "
                    "Weyssenhoff fluid dynamics in a 1+3 covariant approach, "
                    "arXiv:0706.2367v1 (2007)"
                ),
                "url": "https://arxiv.org/html/0706.2367v1",
                "references": "Sec. 3 Eqs. (18)-(29); Sec. 5",
                "role": (
                    "Independent evidence that the Weyssenhoff effective "
                    "stress contains spin-derivative terms and a spin "
                    "transport equation"
                ),
                "project_disposition": (
                    "Structural evidence only. Its normalization is not "
                    "substituted for the audited Phase 3 coefficient."
                ),
            },
            {
                "id": "S4",
                "citation": (
                    "F. W. Hehl, P. von der Heyde & G. D. Kerlick, "
                    "General relativity with spin and torsion and its "
                    "deviations from Einstein's theory, Phys. Rev. D 10, "
                    "1066 (1974)"
                ),
                "url": "https://doi.org/10.1103/PhysRevD.10.1066",
                "references": "Foundational Weyssenhoff/random-spin fluid result",
                "role": "Historical provenance for the selected spin-fluid branch",
                "project_disposition": "Not silently presented as re-derived quotation.",
            },
            {
                "id": "S5",
                "citation": (
                    "P. Luz & F. C. Mena, Local well-posedness of the initial "
                    "value problem in Einstein-Cartan theory, arXiv:2505.22590v1 "
                    "(2025)"
                ),
                "url": "https://arxiv.org/html/2505.22590v1",
                "references": "Secs. 4-5 and theorem in Sec. 5.4",
                "role": (
                    "Geometric EC Cauchy problem with sufficiently regular "
                    "matter prescribed ab initio"
                ),
                "project_disposition": (
                    "Supports the geometric distinction; it does not close "
                    "the selected Weyssenhoff matter model."
                ),
            },
            {
                "id": "S6",
                "citation": (
                    "Phase 3 report 02, research/v3/02_INDEPENDENT_EC_DERIVATION.md"
                ),
                "url": "repository://research/v3/02_INDEPENDENT_EC_DERIVATION.md",
                "references": "Secs. 2-7",
                "role": "Project convention and algebraic cross-check",
                "project_disposition": "Preserved historical research evidence.",
            },
            {
                "id": "S7",
                "citation": (
                    "Phase 5 reports 01-02 and independent spherical derivation"
                ),
                "url": "repository://research/v5/",
                "references": "research/v5/01_COVARIANT_EQUATIONS.md and 02_SPIN_FLUID_DERIVATION.md",
                "role": "General spherical LC identities and C1 initial-slice closure",
                "project_disposition": (
                    "Reused only as historical baseline; no Phase 5 engine is "
                    "called by the independent audit."
                ),
            },
            {
                "id": "S8",
                "citation": (
                    "W. Arkuszewski, W. Kopczyński & V. N. Ponomariev, "
                    "Matching conditions in the Einstein-Cartan theory of "
                    "gravitation, Commun. Math. Phys. 45, 183-190 (1975)"
                ),
                "url": "https://doi.org/10.1007/BF01629248",
                "references": "Einstein-Cartan matching conditions and Weyssenhoff sphere",
                "role": "Boundary/junction literature",
                "project_disposition": (
                    "Inspected as a possible matching framework; no equation "
                    "is selected or implemented in Phase 6."
                ),
            },
            {
                "id": "S9",
                "citation": (
                    "G. F. Bressange, On the extension of the concept of "
                    "Thin Shells to the Einstein-Cartan Theory, Class. "
                    "Quantum Grav. 17, 2509 (2000)"
                ),
                "url": "https://doi.org/10.1088/0264-9381/17/13/304",
                "references": "Thin-shell formalism and conservation constraint",
                "role": "Distributional boundary alternative",
                "project_disposition": (
                    "Not adopted because surface stress/spin variables and "
                    "the Phase 6 matter closure are absent."
                ),
            },
            {
                "id": "S10",
                "citation": (
                    "S. Khakshournia & R. Mansouri, Revisiting the Israel "
                    "junction conditions in Einstein-Cartan gravity, "
                    "arXiv:2006.04044v1 (2020)"
                ),
                "url": "https://arxiv.org/html/2006.04044v1",
                "references": "Generalized jump relation under explicit torsion assumptions",
                "role": "Riemann-Cartan junction alternative",
                "project_disposition": (
                    "Not adopted; its torsion discontinuity and tangential "
                    "torsion assumptions are not the Phase 6 boundary data."
                ),
            },
        ],
        "non_mixing_rule": (
            "The Dirac-spinor p_eff=p+q_D, alpha=9*kappa/16 branch is not "
            "used in Phase 6."
        ),
    }


def gate_decision() -> dict[str, Any]:
    return {
        "phase": "6",
        "model_id": "V6-DYNAMICAL-INHOMOGENEOUS-EC-GATE-1",
        "decision": "NO-GO",
        "solver_authorized": False,
        "decision_basis": [
            "The Cartan equation is algebraic in torsion for minimal ECSK.",
            "The selected random-spin scalar reduction is independently verified only as a conditional C1 identity.",
            "A full Weyssenhoff effective stress includes derivative spin terms and is not diagonal perfect-fluid data by default.",
            "A spin transport equation and compatibility of the random-spin average with radial evolution are unresolved.",
            "No closed matter principal symbol, characteristic speeds, or boundary-compatible initial-value system was established.",
        ],
        "allowed_scope": [
            "Independent covariant identity checks",
            "Formal equation inventory and source audit",
            "Independent reproduction of the Phase 5 initial trapped slice",
            "Explicitly blocked experiment configurations and reports",
        ],
        "blocked_scope": [
            "Radial method-of-lines or finite-volume solver",
            "Time-step or temporal convergence claims",
            "Dynamic trapped-region persistence",
            "Dynamic central curvature regularity",
            "Spin-sensitivity trajectories",
            "Turning-point or post-turning-point trajectories",
        ],
        "classification_vocabulary": {
            "verified": "Independently reproduced under documented assumptions.",
            "supported": "Consistent with evidence but not independently established in full.",
            "conditional": "Depends on an explicit additional assumption.",
            "unresolved": "Insufficient mathematical or numerical evidence.",
            "rejected": "Contradicted by the derived equations or validation.",
            "not_tested": "Not investigated because the gate blocked implementation.",
        },
    }


def software_environment() -> dict[str, Any]:
    packages = {}
    for name in (
        "numpy",
        "scipy",
        "sympy",
        "matplotlib",
        "pytest",
    ):
        try:
            packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            packages[name] = "NOT_INSTALLED"
    return {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "platform": platform.system(),
        "machine": platform.machine(),
        "packages": packages,
        "phase6_solver": "NOT_IMPLEMENTED",
    }


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    covariant = audit()
    root = REPOSITORY_ROOT
    initial_data = reproduce(root)
    files: dict[str, Any] = {
        "phase6_gate_decision.json": gate_decision(),
        "equation_inventory.json": inventory(),
        "source_register.json": source_register(),
        "independent_covariant_audit.json": covariant,
        "phase5_initial_data_reproduction.json": initial_data,
        "experiment_status.json": {
            "phase": "6",
            "decision": "NO-GO",
            "experiments": list(EXPERIMENTS),
            "trajectory_artifacts": [],
        },
        "software_environment.json": software_environment(),
        "validation_summary.json": {
            "phase": "6",
            "decision": "NO-GO",
            "validation_settings": {
                "symbolic_arithmetic": "exact SymPy simplification",
                "phase5_source_experiment": "V5-EXP-012",
                "phase5_source_grid_points": 401,
                "chi_recompute_absolute_tolerance": 2.0e-12,
                "hamiltonian_absolute_bound": 3.0e-11,
                "effective_energy_absolute_bound": 1.0e-12,
                "radial_momentum_absolute_bound": 1.0e-12,
                "time_step": "NOT_APPLICABLE",
                "radial_evolution_method": "NOT_IMPLEMENTED",
            },
            "validations": {
                "covariant_audit": covariant["overall_gate"],
                "phase5_initial_data_reproduction": {
                    "all_checks_pass": initial_data["all_checks_pass"],
                    "trapped_point_count": initial_data["recomputed"][
                        "trapped_point_count"
                    ],
                    "minimum_chi": initial_data["recomputed"]["minimum_chi"],
                    "time_evolution": initial_data["time_evolution"],
                },
            },
            "dynamical_solver": "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED",
            "historical_phases": "NOT_MODIFIED",
            "zenodo": "NOT_MODIFIED",
        },
    }
    for name, value in files.items():
        _write_json(output_dir / name, value)

    (output_dir / "reproduction_command.txt").write_text(
        ".\\.venv\\Scripts\\python.exe "
        "research/v6/validation/run_phase6_validation.py "
        "--output-dir research/v6/artifacts\n"
        ".\\.venv\\Scripts\\python.exe -m pytest "
        "research/v6/tests -q\n",
        encoding="utf-8",
    )

    manifest = {
        "phase": "6",
        "decision": "NO-GO",
        "files": {
            path.name: _sha256(path)
            for path in sorted(output_dir.iterdir())
            if path.is_file() and path.name != "sha256_manifest.json"
        },
    }
    _write_json(output_dir / "sha256_manifest.json", manifest)
    return {
        "artifact_count": len(manifest["files"]) + 1,
        "hashed_file_count": len(manifest["files"]),
        "decision": "NO-GO",
        "covariant_checks": covariant["geometry"]["pass"],
        "initial_data_checks": initial_data["all_checks_pass"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPOSITORY_ROOT / "research" / "v6" / "artifacts",
    )
    args = parser.parse_args()
    result = run(args.output_dir.resolve())
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["initial_data_checks"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
