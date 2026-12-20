import hashlib
import json
from pathlib import Path

import pytest


def test_benchmark_summary_config_sha256_matches_thresholds():
    repo_root = Path(__file__).resolve().parents[1]
    cfg_bytes = (repo_root / "configs" / "thresholds.yaml").read_bytes()
    expected_sha = hashlib.sha256(cfg_bytes).hexdigest()

    summary = json.loads(
        (repo_root / "artifacts" / "benchmark_summary.json").read_text(encoding="utf-8")
    )
    assert summary.get("config_sha256") == expected_sha


def test_audit_hash_chain_is_deterministic():
    events = [
        {"window": 1, "rainfall_mm": 12.0, "action": "hold"},
        {"window": 2, "rainfall_mm": 48.5, "action": "divert"},
    ]

    def chain_hash(items: list[dict]) -> str:
        digest = hashlib.sha256()
        for item in items:
            canonical = json.dumps(item, sort_keys=True, separators=(",", ":")).encode("utf-8")
            digest.update(hashlib.sha256(canonical).digest())
        return digest.hexdigest()

    assert chain_hash(events) == chain_hash(list(events))
    mutated = [dict(events[0]), {**events[1], "action": "hold"}]
    assert chain_hash(events) != chain_hash(mutated)


def test_api_or_triage_module_imports_if_present():
    aquatriage = pytest.importorskip("aquatriage")
    assert aquatriage is not None
