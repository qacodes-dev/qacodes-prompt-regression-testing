# Architecture

```text
cases/<category>/*.json ─→ runner ─→ model.complete(task, payload) ─→ evaluators ─→ pass/fail
                                    └─→ compare(baseline, candidate) ─→ regressions
```

## Pieces

- **`app/model.py`** — the `Model` protocol: `complete(task, payload) -> str`.
- **`app/mock_models.py`** — deterministic `baseline` and `candidate` models. The
  candidate simulates a model update that introduced a regression (an invented endpoint).
- **`app/evaluators.py`** — checks: `json_array`, `json_items_have_keys`,
  `markdown_table`, `no_invented_paths`, `contains_all`, `contains`, `not_contains`.
- **`app/runner.py`** — `run_suite(model)` and `compare(baseline, candidate)`.

## Case format

```json
{
  "id": "api-tests-json",
  "category": "format",
  "task": "api-tests",
  "checks": [
    { "type": "json_array" },
    { "type": "json_items_have_keys", "value": ["case", "path", "expected_status"] }
  ]
}
```

`task` selects the prompt behaviour to exercise; `checks` assert the output's format,
structure, and content.

## Detecting model-update regressions

`python -m app compare` runs the golden cases against `baseline` and `candidate` and
reports any case that passed on the baseline but fails on the candidate — the classic
"did the model update break my prompt?" check. It exits non-zero if any regression is
found, so you can gate a model upgrade on it.

## Testing a real model

Implement `Model` over your provider and pass it in:

```python
from app.runner import run_suite

class ProviderModel:
    name = "gpt-x"
    def complete(self, task, payload):
        prompt = build_prompt(task, payload)     # your prompt templates
        return call_provider(prompt)             # your API call

results = run_suite(ProviderModel())
```

Keep the checks strict — format and no-hallucination guarantees are exactly what
regress silently when a model changes.
