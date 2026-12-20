# AquaTriage Overview

## Purpose
Evaluates flow thresholds deterministically and records benchmark summaries bound to the SHA-256 digest of `configs/thresholds.yaml`.

## Architecture
- `configs/thresholds.yaml`: Threshold ratios and default seed/window settings.
- `src/aquatriage/`: Triage logic, API/audit components, and `aquatriage-bench` entrypoint.
- `artifacts/benchmark_summary.json`: Sealed benchmark output.
- `tests/`: Scoped test suite (always run `.venv/bin/pytest tests`, never bare `pytest` from `~`).
