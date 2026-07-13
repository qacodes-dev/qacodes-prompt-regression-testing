# Contributing

Thanks for helping improve the qa.codes prompt regression testing framework.

## Ways to contribute

- Add test cases under `cases/<category>/`
- Add an evaluator check type in `app/evaluators.py`
- Improve the mock models or the docs

## Local setup

```bash
python -m pytest              # unit + runner + compare tests
python -m app run            # run the baseline suite
python -m app compare        # baseline vs candidate (shows the regression)
```

(Optionally `pip install -e ".[dev]"` for pytest.)

## Guidelines

- **Synthetic only.** No real endpoints, selectors, or PII in cases.
- **Deterministic.** No live network in the default suite.
- **Keep baseline clean.** Demonstrate regressions on the `candidate` model, not baseline.
- **Don't loosen checks** to make output pass — format and no-hallucination guarantees are
  the point.

## Quality gate

Run `python -m pytest` and `python -m app run` before opening a PR, and use the PR template.
