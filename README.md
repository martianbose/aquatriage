# AquaTriage

Weather-aware water triage, deterministic threshold evaluation, CLI benchmarking, and SHA-256 config-sealed reporting.

## Setup

```zsh
cd ~/Desktop/aquatriage
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/pip install -e '.[dev]'
```

## Benchmark & Tests

```zsh
.venv/bin/aquatriage-bench --config configs/thresholds.yaml --seed 42 --windows 20 --output-json artifacts/benchmark_summary.json
.venv/bin/pytest tests
```
