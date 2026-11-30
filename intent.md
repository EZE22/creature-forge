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

## Who it is for
Me as a learner, and my students as a teaching example.

## Done looks like

### Phase 1: Core
- One command turns an idea into a valid card
- Stats, Abilities and Habitat workers and the Lore agent run in parallel
- A failed or slow part shows as "Unknown" instead of crashing the card
- Each card is saved to ChromaDB and the 3 closest creatures feed the next run
- Evals score schema, rules, judge quality, uniqueness and parallel vs sequential timing

### Phase 2: Front end
- A FastAPI backend exposes the workflow as a web API
- A React front end lets a user type an idea and see the card

### Phase 3: Deploy
- Docker image, then Kubernetes with a persistent volume for ChromaDB

### Every phase
- CI is green on every pull request, with no Ollama or API keys needed
- Production standards: typed, linted, tested, logged, documented

## Out of scope
- Hosted models or API keys
- User accounts

## Constraints
- Runs locally on Ollama: qwen3:14b and nomic-embed-text
- Windows 11, 12 GB VRAM, so parallel calls may queue