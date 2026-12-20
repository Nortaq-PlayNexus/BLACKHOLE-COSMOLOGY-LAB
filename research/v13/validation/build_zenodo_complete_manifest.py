"""Build the complete local preservation manifest for research/zenodo.

This is preservation tooling. It does not modify any Zenodo artifact.
The manifest is written outside research/zenodo so it can cover every file
without a self-reference exclusion.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
ZENODO_ROOT = REPO_ROOT / "research" / "zenodo"
DEFAULT_OUTPUT = REPO_ROOT / "research" / "v13" / "artifacts" / "zenodo_complete_preservation_manifest.json"
ORIGINAL_RECEIPT = Path("C:/Users/PlayNexus/AppData/Local/Temp/opencode/phase7_zenodo_pre_hashes.json")
PREVIOUS_AUDIT = Path("C:/Users/PlayNexus/AppData/Local/Temp/opencode/v13_zenodo_coverage_audit.json")


def _git(*arguments: str) -> str:
    return subprocess.check_output(["git", *arguments], cwd=REPO_ROOT, text=True)


def _classify(path: Path) -> list[str]:
    relative = path.relative_to(ZENODO_ROOT).as_posix()
    name = path.name
    categories: list[str] = []
    if path.suffix == ".zip":
        if "part" in name:
            categories.append("split_archive_part")
        elif "stages" in relative:
            categories.append("split_archive_part" if "part" in name else "publication_archive")
        else:
            categories.append("publication_archive")
    if path.suffix in {".py", ".ps1"}:
        categories.append("build_script")
    if (
        name.startswith(("zenodo_metadata", "draft_record", "published_depositions"))
        or name == "v8_draft_record.json"
        or (name == "metadata.json" and "stages" in relative)
    ):
        categories.append("zenodo_metadata")
    if "receipt" in name or relative == "VERSION_CHAIN_STATE.md":
        categories.append("publication_receipt")
    if name.startswith(("bundle_manifest", "manifest")) or name == "stage_summary.json":
        categories.append("manifest_or_checksum")
    if name.endswith(".md") or name.endswith(".png"):
        categories.append("supporting_evidence")
    if "__pycache__" in path.parts or path.suffix == ".pyc":
        categories.append("temporary_generated_cache")
    if not categories:
        categories.append("unknown_requires_investigation")
    return sorted(set(categories))


def build(output: Path) -> dict[str, Any]:
    receipt = json.loads(ORIGINAL_RECEIPT.read_text(encoding="utf-8"))
    receipt_paths = {entry["path"] for entry in receipt["files"]}
    tracked = set(_git("ls-files", "research/zenodo").splitlines())
    untracked = set(_git("ls-files", "--others", "--exclude-standard", "research/zenodo").splitlines())
    ignored = set(_git("ls-files", "--others", "--ignored", "--exclude-standard", "research/zenodo").splitlines())

    entries = []
    for path in sorted(ZENODO_ROOT.rglob("*")):
        if not path.is_file() and not path.is_symlink():
            continue
        relative = path.relative_to(ZENODO_ROOT).as_posix()
        repository_relative = path.relative_to(REPO_ROOT).as_posix()
        data = path.read_bytes() if path.is_file() else b""
        tracking = "tracked" if repository_relative in tracked else "untracked"
        if repository_relative in ignored:
            tracking = "ignored"
        entries.append(
            {
                "path": repository_relative,
                "path_relative_to_zenodo": relative,
                "bytes": path.stat().st_size,
                "sha256": hashlib.sha256(data).hexdigest() if path.is_file() else None,
                "git_tracking": tracking,
                "is_symlink": path.is_symlink(),
                "classification": _classify(path),
                "in_original_14_file_receipt": relative in receipt_paths,
            }
        )

    current = {entry["path"]: entry for entry in entries}
    if PREVIOUS_AUDIT.is_file():
        previous = json.loads(PREVIOUS_AUDIT.read_text(encoding="utf-8"))
        prior = {entry["path"]: entry for entry in previous["items"]}
        missing = sorted(set(prior) - set(current))
        new = sorted(set(current) - set(prior))
        changed = [
            path
            for path in sorted(set(prior) & set(current))
            if prior[path]["bytes"] != current[path]["bytes"]
            or prior[path]["sha256"] != current[path]["sha256"]
        ]
        if missing or new or changed:
            raise RuntimeError(
                "current inventory differs from the previous audit: "
                + json.dumps({"missing": missing, "new": new, "changed": changed})
            )
        comparison = {"previous_audit": str(PREVIOUS_AUDIT), "status": "MATCH"}
    else:
        comparison = {"previous_audit": str(PREVIOUS_AUDIT), "status": "UNAVAILABLE"}

    manifest = {
        "schema_version": "blackhole-cosmology-lab.zenodo-preservation.v1",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "repository_head": _git("rev-parse", "HEAD").strip(),
        "repository_branch": _git("branch", "--show-current").strip(),
        "source_directory": "research/zenodo",
        "original_receipt": str(ORIGINAL_RECEIPT),
        "previous_audit_comparison": comparison,
        "file_count": len(entries),
        "tracking_counts": {
            status: sum(entry["git_tracking"] == status for entry in entries)
            for status in ("tracked", "untracked", "ignored")
        },
        "original_receipt_covered_count": sum(
            entry["in_original_14_file_receipt"] for entry in entries
        ),
        "files": entries,
        "scope_note": (
            "Local SHA-256 preservation baseline only. It records file identity; it is not "
            "external proof of authenticity or scientific correctness."
        ),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {
        "output": str(output),
        "file_count": manifest["file_count"],
        "tracking_counts": manifest["tracking_counts"],
        "original_receipt_covered_count": manifest["original_receipt_covered_count"],
        "repository_head": manifest["repository_head"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    if args.output.exists() and not args.force:
        raise SystemExit(f"refusing to overwrite existing manifest: {args.output}")
    print(json.dumps(build(args.output.resolve()), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
