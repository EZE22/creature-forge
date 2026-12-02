# Creature Forge: Intent

## What
A mythical creature generator. The user types a short creature idea, like "lava salamander", and the app returns one bestiary card with stats, abilities, habitat and backstory.

## Why
To practice the parallelization pattern as an FDE would meet it with a customer:
- A workflow that runs independent parts at the same time
- One real agent inside it (Lore)
- Retrieval from a vector database (RAG)
- Evals that prove the output is good
- A front end a customer can see and use
- Design patterns used the way they are on real engagements: Repository for the vector store, and Retry with Circuit Breaker from the shared provider package

## Who it is for
Me as a learner, and my students as a teaching example.

## Done looks like

### Phase 1: Core
- One command turns an idea into a valid card
- Stats, Abilities and Habitat workers and the Lore agent run in parallel
- A failed or slow part shows as "Unknown" instead of crashing the card
- Every model call goes through the shared LLMProvider package; no provider code lives in this repo
- Prompts live in their own files, so they can be reviewed and versioned
- Each card is saved to ChromaDB and the 3 closest creatures feed the next run
- Every run logs a run id on each line and records tokens, cost estimate, latency and step count
- Evals score real model output on a golden set: schema, rules, judge quality, uniqueness, and parallel vs sequential timing

### Phase 2: Front end
- A FastAPI backend exposes the workflow as a web API
- A React front end lets a user type an idea and see the card

### Phase 3: Deploy
- Docker image with a health check, then Kubernetes with a persistent volume for ChromaDB

### Every phase
- CI is green on every pull request, with no Ollama or API keys needed
- Production standards: typed, linted, tested, logged, documented, with all settings from config

## Out of scope
- User accounts
- Building provider code in this repo (it belongs in the shared package)

## Constraints
- Runs locally on Ollama by default: qwen3:14b and nomic-embed-text
- No hosted model access for now; the shared package keeps the door open to add one later by config
- Windows 11, 12 GB VRAM, so parallel calls may queue
