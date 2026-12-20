"""Check that antisymmetric material-frame rotation preserves spin magnitude."""

import json

import sympy as sp


def run_checks() -> dict[str, object]:
    s11, s12, s13, s22, s23, s33 = sp.symbols("s11 s12 s13 s22 s23 s33", real=True)
    o12, o13, o23 = sp.symbols("o12 o13 o23", real=True)
    sigma = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
    omega = sp.Matrix([[0, o12, o13], [-o12, 0, o23], [-o13, -o23, 0]])
    rotation = sp.zeros(3)
    for i in range(3):
        for j in range(3):
            rotation[i, j] = sum(
                sigma[i, k] * omega[j, k] + sigma[k, j] * omega[i, k]
                for k in range(3)
            )
    contraction = sp.expand(sum(sigma[i, j] * rotation[i, j] for i in range(3) for j in range(3)))
    return {
        "contraction": str(sp.factor(contraction)),
        "magnitude_preserved": sp.simplify(contraction) == 0,
    }


def main() -> int:
    result = run_checks()
    print(json.dumps(result, indent=2))
    return 0 if result["magnitude_preserved"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
