"""Index-symmetry test for the two Phase 24 candidate spin equations."""

import json
import sympy as sp


def run_checks() -> dict[str, object]:
    s11, s12, s13, s22, s23, s33 = sp.symbols("s11 s12 s13 s22 s23 s33", real=True)
    o12, o13, o23 = sp.symbols("o12 o13 o23", real=True)
    sigma = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
    omega = sp.Matrix([[0, o12, o13], [-o12, 0, o23], [-o13, -o23, 0]])
    candidate_a = omega * sigma - sigma * omega
    candidate_b = omega * sigma + sigma * omega
    return {
        "candidate_A_symmetric": sp.simplify(candidate_a - candidate_a.T) == sp.zeros(3),
        "candidate_B_antisymmetric": sp.simplify(candidate_b + candidate_b.T) == sp.zeros(3),
        "candidate_A_contracts_sigma_to_zero": sp.simplify(sum(sigma[i, j] * candidate_a[i, j] for i in range(3) for j in range(3))) == 0,
        "candidate_B_is_algebraic_constraint_if_nonzero": str(sp.factor(candidate_b)),
    }


def main() -> int:
    result = run_checks()
    print(json.dumps(result, indent=2))
    return 0 if result["candidate_A_symmetric"] and result["candidate_B_antisymmetric"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
