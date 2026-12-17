from __future__ import annotations

import json
from pathlib import Path


def test_seed_sources_are_distinct_and_have_limitations() -> None:
    source_path = Path(__file__).parents[2] / "research/sources/library.json"
    records = json.loads(source_path.read_text(encoding="utf-8"))
    ids = [record["source_id"] for record in records]
    assert len(ids) == len(set(ids))
    assert all(record["limitations"] for record in records)
    assert any("Planck" in record["title"] for record in records)
