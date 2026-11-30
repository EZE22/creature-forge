# 0001: Use uv for dependencies and environments

Date: 2026-11-30
Status: Accepted

## Context
The project needs pinned versions in a lock file, separate runtime and dev dependencies, and the same setup on my laptop and in CI.

## Decision
Use uv. pyproject.toml lists the version ranges. uv.lock pins the exact versions. Dev tools live in a separate dev group and never ship with the app. CI installs with `uv sync --locked`, so it fails if the lock file is out of date.

## Alternatives considered
- pip with requirements.txt: no lock file built in, and runtime and dev are harder to keep separate
- pip-tools: works, but needs extra files and is slower

## Consequences
- One command, `uv sync`, sets up any machine the same way
- Contributors must install uv first
- On this Windows laptop, Smart App Control blocked mypy's compiled files and had to be turned off