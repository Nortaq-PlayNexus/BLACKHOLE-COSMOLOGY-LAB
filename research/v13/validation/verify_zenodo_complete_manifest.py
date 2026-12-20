"""Verify the complete local preservation manifest for research/zenodo.

The verifier is read-only. It rejects malformed manifests, missing files,
changed sizes or hashes, unexpected extra files, absolute paths, path traversal,
and symlinks escaping the audited directory.

Usage:
  python research/v13/validation/verify_zenodo_complete_manifest.py
  python research/v13/validation/verify_zenodo_complete_manifest.py --self-test
"""

from __future__ import annotations

import argparse
import hashlib
import json
import tempfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_MANIFEST = REPO_ROOT / "research" / "v13" / "artifacts" / "zenodo_complete_preservation_manifest.json"
DEFAULT_ZENODO_ROOT = REPO_ROOT / "research" / "zenodo"


def verify(manifest_path: Path, zenodo_root: Path) -> dict[str, Any]:
    violations: list[dict[str, Any]] = []
    if not manifest_path.is_file():
        return {
            "status": "FAIL",
            "manifest": str(manifest_path),
            "violations": [{"kind": "missing_manifest", "path": str(manifest_path)}],
            "file_count": 0,
        }
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as error:
        return {
            "status": "FAIL",
            "manifest": str(manifest_path),
            "violations": [{"kind": "malformed_manifest", "detail": f"{type(error).__name__}: {error}"}],
            "file_count": 0,
        }
    entries = manifest.get("files") if isinstance(manifest, dict) else None
    if not isinstance(entries, list):
        return {
            "status": "FAIL",
            "manifest": str(manifest_path),
            "violations": [{"kind": "malformed_manifest", "detail": "files is not a list"}],
            "file_count": 0,
        }

    root = zenodo_root.resolve()
    expected: dict[str, dict[str, Any]] = {}
    for entry in entries:
        relative = entry.get("path_relative_to_zenodo") if isinstance(entry, dict) else None
        if not isinstance(relative, str) or not relative:
            violations.append({"kind": "invalid_entry", "entry": entry})
            continue
        candidate = Path(relative)
        if candidate.is_absolute() or ".." in candidate.parts:
            violations.append({"kind": "unsafe_path", "path": relative})
            continue
        expected[relative] = entry

    for relative, entry in sorted(expected.items()):
        target = root / relative
        try:
            target.resolve().relative_to(root)
        except ValueError:
            violations.append({"kind": "symlink_escapes_root", "path": relative, "resolved": str(target.resolve())})
            continue
        if not target.exists():
            violations.append({"kind": "missing_file", "path": relative})
            continue
        if target.is_symlink() and not target.resolve().is_relative_to(root):
            violations.append({"kind": "symlink_escapes_root", "path": relative})
            continue
        if not target.is_file():
            violations.append({"kind": "not_a_regular_file", "path": relative})
            continue
        if target.stat().st_size != entry.get("bytes"):
            violations.append(
                {
                    "kind": "size_mismatch",
                    "path": relative,
                    "expected": entry.get("bytes"),
                    "actual": target.stat().st_size,
                }
            )
        actual_hash = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual_hash != entry.get("sha256"):
            violations.append(
                {
                    "kind": "sha256_mismatch",
                    "path": relative,
                    "expected": entry.get("sha256"),
                    "actual": actual_hash,
                }
            )

    actual_paths = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file() or path.is_symlink()
    }
    for extra in sorted(actual_paths - set(expected)):
        violations.append({"kind": "unexpected_extra_file", "path": extra})

    return {
        "status": "PASS" if not violations else "FAIL",
        "manifest": str(manifest_path),
        "zenodo_root": str(root),
        "file_count": len(entries),
        "expected_count": len(expected),
        "actual_count": len(actual_paths),
        "violations": violations,
    }


def _fixture(root: Path) -> tuple[Path, Path, dict[str, Any]]:
    zenodo = root / "research" / "zenodo"
    zenodo.mkdir(parents=True)
    (zenodo / "archive.zip").write_bytes(b"archive\n")
    (zenodo / "metadata.json").write_text('{"version": 1}\n', encoding="utf-8")
    files = []
    for path in sorted(zenodo.rglob("*")):
        if path.is_file():
            files.append(
                {
                    "path_relative_to_zenodo": path.relative_to(zenodo).as_posix(),
                    "bytes": path.stat().st_size,
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                }
            )
    manifest = {"schema_version": "test", "files": files}
    manifest_path = root / "manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    return zenodo, manifest_path, manifest


def _write_manifest(path: Path, manifest: dict[str, Any]) -> None:
    path.write_text(json.dumps(manifest), encoding="utf-8")


def _self_test() -> dict[str, Any]:
    cases: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)

        # 1 correct
        zenodo, manifest_path, manifest = _fixture(root / "correct")
        result = verify(manifest_path, zenodo)
        cases.append({"case": "correct", "expected": "PASS", "actual": result["status"], "pass": result["status"] == "PASS"})

        # 2 changed file
        zenodo, manifest_path, manifest = _fixture(root / "changed")
        (zenodo / "archive.zip").write_bytes(b"changed\n")
        result = verify(manifest_path, zenodo)
        cases.append({"case": "changed_file", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 3 missing file
        zenodo, manifest_path, manifest = _fixture(root / "missing")
        (zenodo / "metadata.json").unlink()
        result = verify(manifest_path, zenodo)
        cases.append({"case": "missing_file", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 4 extra file
        zenodo, manifest_path, manifest = _fixture(root / "extra")
        (zenodo / "extra.bin").write_bytes(b"extra\n")
        result = verify(manifest_path, zenodo)
        cases.append({"case": "unexpected_extra_file", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 5 wrong size
        zenodo, manifest_path, manifest = _fixture(root / "wrong_size")
        manifest["files"][0]["bytes"] = int(manifest["files"][0]["bytes"]) + 1
        _write_manifest(manifest_path, manifest)
        result = verify(manifest_path, zenodo)
        cases.append({"case": "incorrect_size", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 6 wrong hash
        zenodo, manifest_path, manifest = _fixture(root / "wrong_hash")
        manifest["files"][0]["sha256"] = "0" * 64
        _write_manifest(manifest_path, manifest)
        result = verify(manifest_path, zenodo)
        cases.append({"case": "incorrect_sha256", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 7 path traversal
        zenodo, manifest_path, manifest = _fixture(root / "traversal")
        manifest["files"].append({"path_relative_to_zenodo": "../outside.txt", "bytes": 0, "sha256": hashlib.sha256(b"").hexdigest()})
        _write_manifest(manifest_path, manifest)
        result = verify(manifest_path, zenodo)
        cases.append({"case": "path_traversal", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 8 absolute path
        zenodo, manifest_path, manifest = _fixture(root / "absolute")
        outside = root / "absolute" / "outside.txt"
        outside.write_text("outside\n", encoding="utf-8")
        manifest["files"].append({"path_relative_to_zenodo": str(outside.resolve()), "bytes": outside.stat().st_size, "sha256": hashlib.sha256(outside.read_bytes()).hexdigest()})
        _write_manifest(manifest_path, manifest)
        result = verify(manifest_path, zenodo)
        cases.append({"case": "absolute_path", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 9 symlink escaping the root, where supported
        zenodo, manifest_path, manifest = _fixture(root / "symlink")
        outside = root / "symlink" / "outside.txt"
        outside.write_text("outside\n", encoding="utf-8")
        link = zenodo / "escaping-link.txt"
        try:
            link.symlink_to(outside)
        except OSError as error:
            cases.append({"case": "symlink_escape", "expected": "FAIL", "actual": "SKIPPED", "pass": True, "note": f"symlink unsupported: {type(error).__name__}"})
        else:
            manifest["files"].append({"path_relative_to_zenodo": "escaping-link.txt", "bytes": outside.stat().st_size, "sha256": hashlib.sha256(outside.read_bytes()).hexdigest()})
            _write_manifest(manifest_path, manifest)
            result = verify(manifest_path, zenodo)
            cases.append({"case": "symlink_escape", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 10 missing manifest
        result = verify(root / "does-not-exist.json", root)
        cases.append({"case": "missing_manifest", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

        # 11 malformed manifest
        malformed = root / "malformed.json"
        malformed.write_text("{not json", encoding="utf-8")
        result = verify(malformed, root)
        cases.append({"case": "malformed_manifest", "expected": "FAIL", "actual": result["status"], "pass": result["status"] == "FAIL"})

    return {
        "self_test_id": "V13-ZENODO-MANIFEST-ADVERSARIAL-001",
        "case_count": len(cases),
        "passed": sum(case["pass"] for case in cases),
        "failed": sum(not case["pass"] for case in cases),
        "status": "PASS" if all(case["pass"] for case in cases) else "FAIL",
        "cases": cases,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--zenodo-root", type=Path, default=DEFAULT_ZENODO_ROOT)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        result = _self_test()
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result["status"] == "PASS" else 1
    result = verify(args.manifest.resolve(), args.zenodo_root.resolve())
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
