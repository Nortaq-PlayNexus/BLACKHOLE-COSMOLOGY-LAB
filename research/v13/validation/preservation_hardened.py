"""Hardened Phase 13 preservation check with an explicit housekeeping allowlist.

This is a new validation-tooling module. It does not modify the committed
Phase 13 validator or any scientific file. It accepts exactly one authorized
housekeeping change (the `.venv-phase13/` ignore rule) and rejects every other
tracked change outside the Phase 13 work tree.

Usage:
  python research/v13/validation/preservation_hardened.py --check
  python research/v13/validation/preservation_hardened.py --self-test
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_STARTING_HEAD = "b3700a3"
ZENODO_RECEIPT = Path("C:/Users/PlayNexus/AppData/Local/Temp/opencode/phase7_zenodo_pre_hashes.json")
AUTHORIZED_GITIGNORE_LINE = ".venv-phase13/"
PROTECTED_PREFIXES = tuple(f"research/v{index}/" for index in range(8, 14)) + (
    "research/zenodo/",
)


def _git(repo: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", *arguments],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(arguments)} failed in {repo}: {result.stderr.strip()}"
        )
    return result.stdout


def _authorized_gitignore(base: str) -> str:
    lines = base.splitlines()
    if AUTHORIZED_GITIGNORE_LINE in lines:
        return "\n".join(lines) + "\n"
    if ".venv/" not in lines:
        raise RuntimeError("baseline .gitignore has no .venv/ line")
    index = lines.index(".venv/")
    lines.insert(index + 1, AUTHORIZED_GITIGNORE_LINE)
    return "\n".join(lines) + "\n"


def _status_entries(repo: Path) -> list[dict[str, Any]]:
    raw = _git(repo, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    fields = raw.split("\0")
    entries: list[dict[str, Any]] = []
    index = 0
    while index < len(fields):
        field = fields[index]
        if not field:
            index += 1
            continue
        status = field[:2]
        path = field[3:]
        original = None
        if "R" in status or "C" in status:
            original = fields[index + 1]
            index += 2
        else:
            index += 1
        entries.append({"status": status, "path": path, "original": original})
    return entries


def _is_protected(path: str) -> bool:
    return any(path.startswith(prefix) for prefix in PROTECTED_PREFIXES)


def check(
    repo: Path,
    starting_head: str = DEFAULT_STARTING_HEAD,
    zenodo_receipt: Path | None = None,
) -> dict[str, Any]:
    """Run the hardened preservation check and return a JSON-safe report."""

    repo = repo.resolve()
    base_gitignore = _git(repo, "show", f"{starting_head}:.gitignore")
    working_gitignore_path = repo / ".gitignore"
    working_gitignore = (
        working_gitignore_path.read_text(encoding="utf-8")
        if working_gitignore_path.is_file()
        else None
    )
    authorized_text = _authorized_gitignore(base_gitignore)
    gitignore_exact = working_gitignore == authorized_text
    gitignore_changed = working_gitignore != base_gitignore

    entries = _status_entries(repo)
    violations: list[dict[str, Any]] = []
    untracked: list[str] = []
    exemptions: list[dict[str, Any]] = []
    protected_untracked: list[str] = []
    gitignore_status = None

    for entry in entries:
        status = entry["status"]
        path = entry["path"]
        original = entry["original"]
        paths = [path] + ([original] if original else [])
        if path == ".gitignore":
            gitignore_status = status
            if gitignore_exact:
                exemptions.append(
                    {
                        "path": ".gitignore",
                        "status": status,
                        "reason": "authorized .venv-phase13/ ignore rule only",
                        "exact_content_match": True,
                    }
                )
            else:
                violations.append(
                    {
                        "path": ".gitignore",
                        "status": status,
                        "reason": "content differs from the single authorized .venv-phase13/ addition",
                    }
                )
            continue
        if status == "??":
            untracked.append(path)
            if any(_is_protected(item) for item in paths):
                protected_untracked.append(path)
            continue
        if any(_is_protected(item) for item in paths):
            violations.append(
                {
                    "path": path,
                    "original": original,
                    "status": status,
                    "reason": "tracked change inside a protected research or Zenodo path",
                }
            )
        else:
            violations.append(
                {
                    "path": path,
                    "original": original,
                    "status": status,
                    "reason": "tracked change outside the authorized housekeeping path",
                }
            )

    # The authorized change should be present exactly once.
    if not gitignore_changed:
        exemptions.append(
            {
                "path": ".gitignore",
                "status": None,
                "reason": "authorized change not present; baseline state",
                "exact_content_match": True,
            }
        )

    zenodo_report = None
    if zenodo_receipt is not None:
        violations_before_receipt = len(violations)
        report: dict[str, Any] = {
            "receipt": str(zenodo_receipt),
            "status": "FAIL",
            "file_count": 0,
            "hash_failures": [],
            "uncovered_count": None,
            "uncovered_files": [],
        }
        try:
            receipt = json.loads(zenodo_receipt.read_text(encoding="utf-8"))
        except Exception as error:  # missing, unreadable or malformed receipt
            violations.append(
                {
                    "path": "research/zenodo",
                    "status": "receipt-unavailable",
                    "reason": f"Zenodo receipt could not be read: {type(error).__name__}",
                }
            )
            report["error"] = f"{type(error).__name__}: {error}"
        else:
            entries = receipt.get("files") if isinstance(receipt, dict) else None
            if not isinstance(entries, list):
                violations.append(
                    {
                        "path": "research/zenodo",
                        "status": "receipt-malformed",
                        "reason": "Zenodo receipt has no files list",
                    }
                )
                report["error"] = "missing files list"
            else:
                zenodo_root = (repo / "research" / "zenodo").resolve()
                listed: set[str] = set()
                failures: list[str] = []
                for entry in entries:
                    relative = entry.get("path") if isinstance(entry, dict) else None
                    if (
                        not isinstance(relative, str)
                        or Path(relative).is_absolute()
                        or ".." in Path(relative).parts
                    ):
                        violations.append(
                            {
                                "path": str(relative),
                                "status": "receipt-unsafe-path",
                                "reason": "receipt path is absolute, non-string, or contains '..'",
                            }
                        )
                        continue
                    target = zenodo_root / relative
                    try:
                        target.resolve().relative_to(zenodo_root)
                    except ValueError:
                        violations.append(
                            {
                                "path": f"research/zenodo/{relative}",
                                "status": "receipt-unsafe-path",
                                "reason": "receipt path resolves outside research/zenodo",
                            }
                        )
                        continue
                    listed.add(relative)
                    if target.is_symlink():
                        failures.append(relative)
                        violations.append(
                            {
                                "path": f"research/zenodo/{relative}",
                                "status": "receipt-symlink",
                                "reason": "receipt-listed artifact is a symlink",
                            }
                        )
                    elif (
                        not target.is_file()
                        or target.stat().st_size != entry.get("bytes")
                        or hashlib.sha256(target.read_bytes()).hexdigest() != entry.get("sha256")
                    ):
                        failures.append(relative)
                        violations.append(
                            {
                                "path": f"research/zenodo/{relative}",
                                "status": "receipt-mismatch",
                                "reason": "Zenodo artifact differs from the preservation receipt",
                            }
                        )
                actual = {
                    path.relative_to(zenodo_root).as_posix(): path
                    for path in zenodo_root.rglob("*")
                    if path.is_file() or path.is_symlink()
                }
                uncovered = sorted(set(actual) - listed)
                report.update(
                    {
                        "file_count": len(entries),
                        "hash_failures": failures,
                        "uncovered_count": len(uncovered),
                        "uncovered_files": [
                            {
                                "path": relative,
                                "bytes": actual[relative].stat().st_size
                                if actual[relative].is_file()
                                else None,
                                "sha256": hashlib.sha256(actual[relative].read_bytes()).hexdigest()
                                if actual[relative].is_file() and not actual[relative].is_symlink()
                                else None,
                            }
                            for relative in uncovered
                        ],
                    }
                )
        report["status"] = (
            "PASS" if len(violations) == violations_before_receipt else "FAIL"
        )
        zenodo_report = report

    status = "PASS" if not violations else "FAIL"
    return {
        "check_id": "V13-PRESERVATION-HARDENED-001",
        "repository": str(repo),
        "starting_head": starting_head,
        "status": status,
        "authorized_gitignore_change": {
            "line": AUTHORIZED_GITIGNORE_LINE,
            "present": gitignore_changed,
            "exact_content_match": gitignore_exact,
            "git_status": gitignore_status,
        },
        "exemptions": exemptions,
        "violations": violations,
        "untracked_reported_separately": {
            "count": len(untracked),
            "paths": untracked,
        },
        "protected_untracked": protected_untracked,
        "protected_prefixes": list(PROTECTED_PREFIXES),
        "zenodo_receipt_verification": zenodo_report,
        "notes": [
            "Untracked files are reported, not silently treated as protected tracked changes.",
            "Staged, unstaged, deleted and renamed tracked paths are all represented by git status.",
            "No broad ignore of .gitignore or of all paths outside research/v13 is used.",
        ],
    }


def _make_fixture(root: Path) -> Path:
    repo = root / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "phase13@example.invalid")
    _git(repo, "config", "user.name", "Phase 13 Audit")
    (repo / ".gitignore").write_text(".venv/\n__pycache__/\n", encoding="utf-8")
    for index in range(8, 14):
        directory = repo / "research" / f"v{index}"
        directory.mkdir(parents=True)
        (directory / "protected.txt").write_text(f"phase {index}\n", encoding="utf-8")
        if index == 11:
            (directory / "protected file.txt").write_text("space name\n", encoding="utf-8")
    zenodo = repo / "research" / "zenodo"
    zenodo.mkdir(parents=True)
    (zenodo / "protected.txt").write_text("zenodo\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "baseline")
    untracked = zenodo / "untracked.bin"
    untracked.write_bytes(b"baseline untracked\n")
    receipt = {"files": []}
    for path in sorted(zenodo.rglob("*")):
        if path.is_file():
            receipt["files"].append(
                {
                    "path": path.relative_to(zenodo).as_posix(),
                    "bytes": path.stat().st_size,
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                }
            )
    (root / "zenodo_receipt.json").write_text(json.dumps(receipt), encoding="utf-8")
    return repo


def _apply_case(repo: Path, case: str) -> None:
    gitignore = repo / ".gitignore"
    if case == "authorized_gitignore":
        gitignore.write_text(".venv/\n.venv-phase13/\n__pycache__/\n", encoding="utf-8")
    elif case == "different_gitignore":
        gitignore.write_text(".venv/\n.venv-other/\n__pycache__/\n", encoding="utf-8")
    elif case == "modify_phase11":
        (repo / "research/v11/protected.txt").write_text("changed\n", encoding="utf-8")
    elif case == "modify_phase12":
        (repo / "research/v12/protected.txt").write_text("changed\n", encoding="utf-8")
    elif case == "modify_phase13":
        (repo / "research/v13/protected.txt").write_text("changed\n", encoding="utf-8")
    elif case == "modify_zenodo":
        (repo / "research/zenodo/protected.txt").write_text("changed\n", encoding="utf-8")
    elif case == "staged_phase11":
        (repo / "research/v11/protected.txt").write_text("changed\n", encoding="utf-8")
        _git(repo, "add", "research/v11/protected.txt")
    elif case == "delete_phase12":
        (repo / "research/v12/protected.txt").unlink()
    elif case == "rename_phase13":
        _git(repo, "mv", "research/v13/protected.txt", "research/v13/renamed.txt")
    elif case == "new_unrelated_untracked":
        (repo / "notes.txt").write_text("unrelated\n", encoding="utf-8")
    elif case == "modify_untracked_zenodo":
        (repo / "research/zenodo/untracked.bin").write_bytes(b"changed untracked\n")
    elif case == "modify_phase11_space":
        (repo / "research/v11/protected file.txt").write_text("changed\n", encoding="utf-8")
    elif case == "receipt_path_traversal":
        (repo.parent / "zenodo_receipt.json").write_text(
            json.dumps(
                {
                    "files": [
                        {
                            "path": "../outside.txt",
                            "bytes": 0,
                            "sha256": hashlib.sha256(b"").hexdigest(),
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
    elif case == "missing_receipt":
        (repo.parent / "zenodo_receipt.json").unlink()
    else:
        raise ValueError(case)


def self_test() -> dict[str, Any]:
    cases = [
        ("authorized_gitignore", "PASS"),
        ("different_gitignore", "FAIL"),
        ("modify_phase11", "FAIL"),
        ("modify_phase12", "FAIL"),
        ("modify_phase13", "FAIL"),
        ("modify_zenodo", "FAIL"),
        ("staged_phase11", "FAIL"),
        ("delete_phase12", "FAIL"),
        ("rename_phase13", "FAIL"),
        ("new_unrelated_untracked", "PASS"),
        ("modify_untracked_zenodo", "FAIL"),
        ("modify_phase11_space", "FAIL"),
        ("receipt_path_traversal", "FAIL"),
        ("missing_receipt", "FAIL"),
    ]
    results = []
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        for index, (case, expected) in enumerate(cases):
            case_root = root / f"case{index:02d}"
            case_root.mkdir()
            repo = _make_fixture(case_root)
            _apply_case(repo, case)
            report = check(
                repo,
                starting_head="HEAD",
                zenodo_receipt=case_root / "zenodo_receipt.json",
            )
            results.append(
                {
                    "case": case,
                    "expected": expected,
                    "actual": report["status"],
                    "pass": report["status"] == expected,
                    "violations": report["violations"],
                    "untracked_count": report["untracked_reported_separately"]["count"],
                }
            )
    return {
        "self_test_id": "V13-PRESERVATION-ADVERSARIAL-001",
        "case_count": len(results),
        "passed": sum(item["pass"] for item in results),
        "failed": sum(not item["pass"] for item in results),
        "status": "PASS" if all(item["pass"] for item in results) else "FAIL",
        "cases": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        result = self_test()
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result["status"] == "PASS" else 1
    result = check(REPO_ROOT, zenodo_receipt=ZENODO_RECEIPT)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
