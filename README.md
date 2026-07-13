# qacodes-prompt-regression-testing

[![CI](https://github.com/qacodes-dev/qacodes-prompt-regression-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/qacodes-dev/qacodes-prompt-regression-testing/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Runtime: Python 3.11+](https://img.shields.io/badge/python-3.11%2B-brightgreen)
![Difficulty: Advanced](https://img.shields.io/badge/difficulty-advanced-red)
[![qa.codes guide](https://img.shields.io/badge/qa.codes-Prompt%20Engineering-7C3AED)](https://qa.codes/ai/prompt-engineering)

> A framework for turning prompts into **repeatable regression tests** — checking output
> format compliance, structure, and hallucination, and comparing model versions to catch
> behaviour changes. **Offline by default.**

Part of the [qa.codes AI Starter Projects](https://qa.codes/ai/starter-projects).

## 1. What this repository demonstrates

- Treating prompts as **testable, versioned assets** with format/structure checks.
- Catching **hallucinations** (e.g. invented endpoints) deterministically.
- Detecting **model-to-model regressions** — "did the model update break my prompt?"

## 2. Who it is for

- Teams that depend on prompts producing consistent, structured output.
- Engineers evaluating prompts across models and model versions.

## 3. Architecture

```text
cases/*.json + Model → run_suite → checks → pass/fail
                     → compare(baseline, candidate) → regressions
```

Deterministic `baseline` and `candidate` mock models ship as the offline
system-under-test; the candidate has one intentional regression. See
[`docs/architecture.md`](docs/architecture.md).

## 4. Prerequisites

- Python 3.11+ (standard library only for the core).
- `pytest` for the unit tests (`pip install pytest`).

## 5. Five-minute quick start

```bash
git clone https://github.com/qacodes-dev/qacodes-prompt-regression-testing.git
cd qacodes-prompt-regression-testing
python -m app run        # baseline: all cases pass
python -m app compare    # baseline vs candidate: shows the regression
```

## 6. Configuration

None to run the mock suite. To test a real model, implement the `Model` interface and
pass it to `run_suite(...)`; provide any key via the environment or a local `.env` (see
[`.env.example`](.env.example)) — never committed.

## 7. Example workflow

1. `python -m app run` — the baseline model passes every case.
2. `python -m app compare` — the candidate model invents an endpoint
   (`/admin/export`); the suite flags it as a **regression** and exits non-zero.
3. Add your own cases and gate a model upgrade on `compare`.

## 8. Expected output

```text
[REGRESSION] hallucination/no-invented-endpoints: REGRESSED: invented paths: ['/admin/export']

1 regression(s) from baseline to candidate.
```

## 9. Running tests

```bash
python -m pytest      # evaluators, runner, and compare
python -m app run     # baseline suite (gates CI)
```

## 10. Evaluation approach

Each case declares a `task` and a set of `checks` (JSON validity, required keys, table
shape, no invented endpoints, required sections). `run_suite` asserts compliance for one
model; `compare` runs two models and reports any case that regressed from baseline to
candidate — the mechanism you use when a provider ships a new model version.

## 11. Security and privacy

- Offline by default: no network, no credentials, synthetic cases only.
- Testing a real model sends prompts to it (and its provider) — use test data and keep
  keys out of git. See [`SECURITY.md`](SECURITY.md).

## 12. Known limitations

- Checks are deterministic and structural; semantic quality still needs human/LLM review.
- The mock models are illustrative; real providers wrap JSON in prose/code fences you may
  need to strip.
- One regression (`candidate`) is intentional teaching material.

## 13. Extending the project

- Add cases under `cases/<category>/`.
- Add an evaluator check type in `app/evaluators.py` (register it in `CHECKS`).
- Swap the mock models for your real provider via the `Model` interface.

## 14. Related qa.codes guides

- [Prompt Engineering for Testing](https://qa.codes/ai/prompt-engineering)
- [AI Prompt Library](https://qa.codes/ai/prompts)
- [AI Model Testing](https://qa.codes/ai/model-testing)
- [AI Starter Projects](https://qa.codes/ai/starter-projects)

## 15. Troubleshooting

See [`docs/troubleshooting.md`](docs/troubleshooting.md). Common ones: run from the repo
root; `pip install pytest`; a real model failing `json_array` usually means it wrapped the
JSON in markdown — strip code fences before returning.

---

MIT licensed. Maintained as part of [qa.codes](https://qa.codes). Last verified: 2026-07-13.
