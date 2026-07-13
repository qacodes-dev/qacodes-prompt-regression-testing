"""CLI:  python -m app run [--model baseline|candidate]  |  python -m app compare."""

from __future__ import annotations

import sys

from .runner import compare, run_suite
from .model import get_model


def _run(model_name: str) -> int:
    results = run_suite(get_model(model_name))
    for r in results:
        mark = "PASS" if r.passed else "FAIL"
        line = f"[{mark}] {r.category}/{r.id} ({r.task})"
        if r.failures:
            line += "  -> " + "; ".join(r.failures)
        print(line)
    passed = sum(1 for r in results if r.passed)
    print(f"\n{passed}/{len(results)} cases passed for model '{model_name}'.")
    return 0 if passed == len(results) else 1


def _compare() -> int:
    diffs = compare()
    for d in diffs:
        print(f"[{'REGRESSION' if d.regressed else 'ok'}] {d.category}/{d.id}: {d.note}")
    regressions = [d for d in diffs if d.regressed]
    print(f"\n{len(regressions)} regression(s) from baseline to candidate.")
    return 1 if regressions else 0


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "run":
        model = "baseline"
        if "--model" in argv:
            model = argv[argv.index("--model") + 1]
        return _run(model)
    if argv and argv[0] == "compare":
        return _compare()
    print('usage: python -m app run [--model baseline|candidate]  |  python -m app compare')
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
