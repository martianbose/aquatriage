from pathlib import Path
import json
import subprocess
import sys


def test_benchmark_cli(tmp_path: Path) -> None:
    out_json = tmp_path / "summary.json"
    cfg = Path(__file__).resolve().parents[1] / "configs" / "thresholds.yaml"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "aquatriage.bench",
            "--config",
            str(cfg),
            "--seed",
            "42",
            "--windows",
            "20",
            "--output-json",
            str(out_json),
        ],
        check=True,
    )
    data = json.loads(out_json.read_text(encoding="utf-8"))
    assert data["status"] == "ok"
    assert len(data["config_sha256"]) == 64
