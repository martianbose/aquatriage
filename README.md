# AquaTriage

## Overview

**AquaTriage** is a software system designed to assess, prioritize, and coordinate water-related operational events and resource responses in a structured, auditable manner.

### Purpose
- **Standardize triage:** Classify incoming water signals, alerts, or requests according to severity, urgency, and operational impact.
- **Support decision-making:** Combine quantitative indicators with explicit rules or models so operators can allocate attention consistently.
- **Maintain traceability:** Record inputs, routing decisions, and status updates to support review and accountability.

### Core Scope
- **Data ingestion:** Accepts `[telemetry / sensor feeds / manual reports / tabular datasets]` and validates required fields before processing.
- **Prioritization logic:** Applies `[rule-based thresholds / statistical scoring / machine learning models]` to assign triage tiers or queues.
- **Workflow & reporting:** Surfaces prioritized items via `[API endpoints / dashboard / CLI / logs]` for downstream action.

### Intended Users
- Water utility and environmental operations teams
- Engineers and researchers evaluating triage or resource-allocation workflows
- Reviewers inspecting system architecture, reproducibility, and documentation

### Current Status & Limitations
- Repository maturity, supported deployments, and production readiness are `[Prototype / Active Development / Benchmark]`; verify exact dependencies, environment variables, and test coverage in the project files before operational use.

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
