# Creature Forge: Plan

Each step is one Linear issue, one feature branch and one pull request. Tests come first, using a fake model. Merge only when CI is green.

## Phase 0: Setup

| # | Step | Branch type | Tests | Done when |
|---|------|-------------|-------|-----------|
| 0.1 | intent.md and plan.md (MY-90) | docs | None | Both files merged |
| 0.2 | CI and project skeleton | ci | One placeholder test | Lint, format, types and pytest run green on every PR; check required on main |

## Phase 1: Core

| # | Step | Branch type | Tests | Done when |
|---|------|-------------|-------|-----------|
| 1.1 | Config from environment | feat | Missing or bad settings fail with a clear error | .env.example committed, settings validated at startup |
| 1.2 | Card schema | feat | Valid and invalid parts, stats 1 to 10 | Pydantic models for each part and the full card |
| 1.3 | Model client | feat | Timeout, retry, bad reply | One small function reaches Ollama; fake model for tests |
| 1.4 | Stats, Abilities, Habitat workers | feat | Good reply, bad reply, timeout | Each worker returns a checked part |
| 1.5 | Lore worker (plain call) | feat | Same as 1.4 | Returns a checked backstory |
| 1.6 | Fan-out runner | feat | All succeed, one fails, one times out | Four parts run in parallel with a time limit |
| 1.7 | Card builder | feat | Missing part becomes "Unknown" | One valid card every time |
| 1.8 | Command line entry and logging | feat | Run end to end with fake model | One command makes a card; structured logs per step |
| 1.9 | Evals: schema and rules | feat | Known good and bad cards | Runs in CI |
| 1.10 | Evals: judge and timing | feat | Judge reply parsing with fake model | Runs on laptop only, over golden set |
| 1.11 | Vector store: seed and retrieve | feat | Fake embeddings return expected neighbors | 10 seeded creatures, 3 closest passed to all four |
| 1.12 | Vector store: save and uniqueness | feat | Near duplicate is flagged | New cards saved; uniqueness score in evals |
| 1.13 | Lore agent upgrade | feat | Tool choice, step limit, stop reason | Model decides when to search and when to stop |

## Phase 2: Front end

| # | Step | Branch type | Tests | Done when |
|---|------|-------------|-------|-----------|
| 2.1 | FastAPI backend | feat | API tests with fake model | POST an idea, get a card |
| 2.2 | React front end | feat | Component tests | Type an idea, see the card |

## Phase 3: Deploy

| # | Step | Branch type | Tests | Done when |
|---|------|-------------|-------|-----------|
| 3.1 | Docker | feat | Container health check | App runs in Docker, Ollama on host |
| 3.2 | Kubernetes | feat | Probes pass | Runs in Docker Desktop Kubernetes with a persistent volume for ChromaDB |

## CI vs laptop
- CI: lint, format, types, unit tests, schema and rule evals, all with the fake model
- Laptop only: judge evals, timing, real retrieval quality, all with real Ollama

## Docs kept up to date
README, runbook, CHANGELOG, and a short decision note in docs/decisions for each design choice.