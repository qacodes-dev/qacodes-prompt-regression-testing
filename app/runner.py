"""Load JSON test cases, run them against a model, and compare model versions."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from .evaluators import run_check
from .model import Model, get_model

CASES_DIR = Path(__file__).resolve().parent.parent / "cases"


@dataclass
class CaseResult:
    id: str
    category: str
    task: str
    passed: bool
    failures: list[str] = field(default_factory=list)
    output: str = ""


@dataclass
class Diff:
    id: str
    category: str
    baseline_passed: bool
    candidate_passed: bool
    regressed: bool
    note: str


def load_cases(cases_dir: Path = CASES_DIR) -> list[dict]:
    cases: list[dict] = []
    for path in sorted(Path(cases_dir).rglob("*.json")):
        case = json.loads(path.read_text(encoding="utf-8"))
        case.setdefault("category", path.parent.name)
        case.setdefault("id", path.stem)
        cases.append(case)
    return cases


def run_case(model: Model, case: dict) -> CaseResult:
    output = model.complete(case["task"], case.get("payload", {}))
    failures = [detail for check in case.get("checks", []) for ok, detail in [run_check(output, check)] if not ok]
    return CaseResult(case["id"], case["category"], case["task"], not failures, failures, output)


def run_suite(model: Model | None = None, cases_dir: Path = CASES_DIR) -> list[CaseResult]:
    active = model or get_model("baseline")
    return [run_case(active, case) for case in load_cases(cases_dir)]


def compare(
    baseline: Model | None = None,
    candidate: Model | None = None,
    cases_dir: Path = CASES_DIR,
) -> list[Diff]:
    b = baseline or get_model("baseline")
    c = candidate or get_model("candidate")
    diffs: list[Diff] = []
    for case in load_cases(cases_dir):
        rb = run_case(b, case)
        rc = run_case(c, case)
        regressed = rb.passed and not rc.passed
        if regressed:
            note = "REGRESSED: " + "; ".join(rc.failures)
        elif not rb.passed and rc.passed:
            note = "improved"
        else:
            note = "unchanged"
        diffs.append(Diff(case["id"], case["category"], rb.passed, rc.passed, regressed, note))
    return diffs
