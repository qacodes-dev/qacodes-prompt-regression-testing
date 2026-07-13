# Agent instructions

Tool-agnostic guidance for any AI agent (Copilot, Cursor, Codex, or a custom agent)
working in this repository.

## What this repo is

A framework that tests prompt output for format compliance, structure, and
hallucination, and compares model versions to catch regressions. Deterministic mock
models ship as the offline system-under-test.

## Operating rules

1. **Deterministic and offline in CI.** The default suite must not call a network.
2. **Strict checks.** Don't loosen a format/hallucination check to make output pass —
   those guarantees are exactly what a regression suite protects.
3. **Model comparison is the point.** Add regressions to `candidate` (not `baseline`)
   to demonstrate detection; keep `baseline` compliant.
4. **Synthetic only.** Cases and payloads are synthetic — no real endpoints or PII.

## Quality gate

Changes must pass `python -m pytest` and `python -m app run` (baseline).
