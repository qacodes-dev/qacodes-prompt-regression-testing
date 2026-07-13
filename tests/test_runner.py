from app.model import get_model
from app.runner import run_suite


def test_baseline_passes_every_case() -> None:
    results = run_suite(get_model("baseline"))
    assert results, "expected cases"
    failed = [f"{r.category}/{r.id}: {r.failures}" for r in results if not r.passed]
    assert not failed, "baseline should pass all cases:\n" + "\n".join(failed)


def test_candidate_regresses_exactly_the_hallucination_case() -> None:
    results = run_suite(get_model("candidate"))
    failed = [r.id for r in results if not r.passed]
    assert failed == ["no-invented-endpoints"], f"unexpected candidate failures: {failed}"
