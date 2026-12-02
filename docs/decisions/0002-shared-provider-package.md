# 0002: Use the shared LLMProvider package for all model calls

Date: 2026-12-02
Status: Accepted

## Context
Every Agent Build calls a model. Writing a model client inside each repo repeats the same code, and each copy drifts: different timeouts, different retry rules, different fakes in tests. The plan originally had a model client step (1.3) inside Creature Forge.

## Decision
Creature Forge reaches the model only through the shared LLMProvider package. It lives in its own GitHub repo with its own tests and CI. Creature Forge installs it from a pinned Git tag, so CI can install it without a sibling folder.

The package provides:
- One LLMProvider interface. Only the Ollama adapter is built now, because there is no hosted model access. A hosted adapter can be added later without changing builds
- Adapter per provider, Strategy to swap them, Factory to create one from config
- Retry with Circuit Breaker and a timeout around every call
- The fake model that every build's tests use

The old step 1.3 (model client) is removed from this repo's plan.

## Open question
Creature Forge also needs embeddings (nomic-embed-text) for the vector store. Decide when building the package whether embeddings belong in it, so this repo never calls Ollama directly.

## Consequences
- The package must be built and tagged before workers (step 1.4) can be built
- A provider fix is made once and picked up by bumping the tag
- Changing the package needs its own pull request and a new tag before builds can use it
