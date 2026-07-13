# Security policy

## What ships here

A prompt-regression framework, synthetic JSON test cases, deterministic mock models,
and tests. It ships **no credentials, no production URLs, and no customer data**, and by
default makes **no network calls**.

## Safe-use guidance

- **Synthetic only.** No real endpoints, selectors, requirements, or PII in `cases/`.
- **Testing a real model** sends the prompts to that provider. Use test data, and provide
  any key via the environment or a local, git-ignored `.env` (see `.env.example`) — never
  commit it.
- **Hallucination checks** (e.g. `no_invented_paths`) are guardrails — keep them strict.

## Reporting a vulnerability

Open a private security advisory on the repository (GitHub → Security → Report a
vulnerability) rather than a public issue.
