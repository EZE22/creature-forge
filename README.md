# Creature Forge

Mythical creature generator. Type a short creature idea, like "lava salamander", and get one bestiary card with stats, abilities, habitat and backstory.

It is a parallelization workflow: code runs three workers and one Lore agent at the same time, checks each part, and merges them into one card. A ChromaDB vector store supplies similar past creatures, and evals measure card quality.

Status: Phase 0 (setup) is done. No app code yet. See plan.md for the build order and intent.md for the goals.

## Requirements
- Windows, macOS or Linux
- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) with qwen3:14b and nomic-embed-text, for running the app and evals (not needed for tests)

## Setup
```
uv sync
uv run pre-commit install
```

## Run
Not available yet. The command line entry arrives in plan step 1.8.

## Test
```
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy
```
Tests use a fake model, so they need no Ollama and no API keys. CI runs the same checks plus pip-audit on every pull request.

## Evals
Not available yet. Evals score real model output and run on a laptop with Ollama, never in CI (plan step 1.10).

## Known limits
- On 12 GB of VRAM, Ollama may queue the four parallel calls, so the parallel speedup can be small locally
- Windows Smart App Control blocks mypy's compiled files; it must be off on the dev machine
- Model calls depend on the shared LLMProvider package, which is a separate repo

## Docs
- intent.md: what and why
- plan.md: build order
- CHANGELOG.md: changes
- docs/decisions: design decisions
