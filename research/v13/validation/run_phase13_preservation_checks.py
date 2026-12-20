"""Run both Phase 13 preservation validators and propagate failures."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMANDS = [
    ("hardened_preservation", [sys.executable, str(HERE / "preservation_hardened.py"), "--check"]),
    ("complete_zenodo_manifest", [sys.executable, str(HERE / "verify_zenodo_complete_manifest.py")]),
]


def main() -> int:
    results = []
    for name, command in COMMANDS:
        completed = subprocess.run(command, capture_output=True, text=True, check=False)
        try:
            payload = json.loads(completed.stdout)
        except json.JSONDecodeError:
            payload = None
        results.append(
            {
                "name": name,
                "command": command,
                "exit_code": completed.returncode,
                "status": payload.get("status") if isinstance(payload, dict) else None,
                "stderr": completed.stderr.strip() or None,
            }
        )
        print(json.dumps(results[-1], sort_keys=True))
    return 0 if all(item["exit_code"] == 0 for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
