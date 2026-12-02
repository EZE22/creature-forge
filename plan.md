# Creature Forge: Plan

Each step is one Linear issue, one feature branch and one pull request. Tests come first, using the fake model from the shared provider package. Merge only when CI is green.

## Phase 0: Setup

| # | Step | Branch type | Tests | Done when |
|---|------|-------------|-------|-----------|
| 0.1 | intent.md and plan.md (MY-90) | docs | None | Done |
| 0.2 | CI and project skeleton (MY-91) | ci | Version test | Done; required check enforced since the repo went public |
| 0.3 | Align docs with updated standards (MY-92) | docs | None | intent, plan, README, CHANGELOG and decision note 0002 merged |

## Prerequisite: shared provider package

Built in its own repo, with its own tests, CI and a Git tag. Creature Forge installs it from that pinned tag. See docs/decisions/0002-shared-provider-package.md.

- One LLMProvider interface, with an Ollama adapter now and room for a hosted provider later
- Adapter per provider, Strategy to swap them, Factory to create one from config
- Retry with Circuit Breaker around every model call, plus timeouts
- The fake model used in every build's tests

Steps 1.4 onward need this package. Steps 1.1 to 1.3 do not.

## Phase 1: Core

| # | Step | Kind | Tests | Done when |
|---|------|------|-------|-----------|
| 1.1 | Config | Plain code | Missing or bad settings fail with a clear error | .env.example committed; provider, model names, timeouts, step limits, time limit, similarity threshold and paths all validated at startup |
| 1.2 | Card schema | Plain code | Valid and invalid parts, stats 1 to 10 | Pydantic models for each part and the full card |
| 1.3 | Prompt files | Plain code | Missing prompt file fails clearly | One prompt file per worker in prompts/, loaded by name |
| 1.4 | Stats, Abilities, Habitat workers | Workflow steps | Good reply, bad reply, timeout | Each worker calls the shared provider once and returns a checked part |
| 1.5 | Lore worker (plain call) | Workflow step | Same as 1.4 | Returns a checked backstory |
| 1.6 | Fan-out runner | Workflow | All succeed, one fails, one times out | Four parts run in parallel within the time limit |
| 1.7 | Card builder | Plain code | Missing part becomes "Unknown" | One valid card every time |
| 1.8 | Command line entry and logging | Plain code | Run end to end with fake model | One command makes a card; structured logs with a run id on every line, no secrets or prompts in full |
| 1.9 | Run metrics | Plain code | Metrics add up across fake calls | Tokens, cost estimate, latency and step count recorded per run |
| 1.10 | Evals baseline | Laptop only | Scoring logic tested with fixed cards | Golden set of about 10 ideas scored on real output: schema, rules, judge, parallel vs sequential timing |
| 1.11 | Vector store: seed and retrieve | Plain code, Repository | Fake embeddings return expected neighbors | 10 seeded creatures; 3 closest passed to all four workers; workers never touch ChromaDB directly |
| 1.12 | Vector store: save and uniqueness | Plain code, Repository | Near duplicate is flagged | New cards saved; uniqueness added to evals; evals rerun to see if retrieval helped |
| 1.13 | Lore agent upgrade | Agent | Tool choice, bad tool arguments, step limit, stop reason | Model decides when to search past creatures and when to stop |

## Phase 2: Front end

| # | Step | Kind | Tests | Done when |
|---|------|------|-------|-----------|
| 2.1 | FastAPI backend | Plain code | API tests with fake model | POST an idea, get a card; health endpoint |
| 2.2 | React front end | Plain code | Component tests | Type an idea, see the card |

## Phase 3: Deploy

| # | Step | Kind | Tests | Done when |
|---|------|------|-------|-----------|
| 3.1 | Docker | Config | Container health check | App runs in Docker, Ollama on host |
| 3.2 | Kubernetes | Config | Probes pass, manifests validated | Runs in Docker Desktop Kubernetes with a persistent volume for ChromaDB |

## Design patterns

| Pattern | Where | Why |
|---------|-------|-----|
| Repository | Vector store (1.11, 1.12) | Workers and the agent ask for "similar creatures" without knowing ChromaDB exists, so the store can be swapped or faked in tests |
| Retry and Circuit Breaker | Shared provider package | Local models time out and fail; retries recover, the breaker stops hammering a dead model |
| Adapter, Strategy, Factory | Shared provider package | Add or swap a provider by config, not code; Ollama and the fake model today |

## CI vs laptop
- CI: lint, format, types, unit tests (including schema and rule checks on fixed cards), coverage floor and pip-audit, all with the fake model
- Laptop only: evals on real model output, timing, and retrieval quality, all with real Ollama

## Docs kept up to date
README, runbook, CHANGELOG, and a short decision note in docs/decisions for each design choice.
