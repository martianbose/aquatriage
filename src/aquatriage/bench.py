from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AquaTriage benchmark summary.")
    parser.add_argument("--config", required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--windows", type=int, default=20)
    parser.add_argument("--output-json", required=True)
    args = parser.parse_args()

    cfg_path = Path(args.config)
    cfg_bytes = cfg_path.read_bytes()
    out_path = Path(args.output_json)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    summary = {
        "seed": args.seed,
        "windows": args.windows,
        "config_path": str(cfg_path),
        "config_sha256": hashlib.sha256(cfg_bytes).hexdigest(),
        "status": "ok",
    }
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
