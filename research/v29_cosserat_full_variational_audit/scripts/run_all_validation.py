"""Run every v29 reproducible validation script in dependency order."""
from __future__ import annotations

import datetime
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORDER = [
    "verify_material_connection.py",
    "torsion_double_counting.py",
    "cartan_holst_variation.py",
    "spin_models.py",
    "weyssenhoff_dirac_limits.py",
    "noether_currents.py",
    "constraint_dof_dirac.py",
    "stability_hyperbolicity.py",
    "independent_validation.py",
]


def main():
    rows = []
    all_ok = True
    for name in ORDER:
        p = ROOT / "scripts" / name
        cp = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(p)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        out = (cp.stdout or "").strip()
        err = (cp.stderr or "").strip()
        ok = cp.returncode == 0
        all_ok = all_ok and ok
        rows.append(
            {
                "script": f"scripts/{name}",
                "exit_code": cp.returncode,
                "status": "PASS" if ok else "FAIL",
                "stdout_tail": out.splitlines()[-12:],
                "stderr_tail": err.splitlines()[-12:],
            }
        )
        print(name, "PASS" if ok else "FAIL")
        if not ok:
            print(out)
            print(err)
    summary = {
        "experiment": "V29_RUN_ALL_VALIDATION",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "python": sys.version,
        "all_scripts_exit_zero": all_ok,
        "rows": rows,
    }
    outdir = ROOT / "validation"
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "RUN_ALL_VALIDATION.json").write_text(
        json.dumps(summary, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print("all_scripts_exit_zero", all_ok)
    raise SystemExit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
