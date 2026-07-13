from app.runner import compare


def test_compare_flags_the_regression() -> None:
    diffs = compare()
    regressions = [d.id for d in diffs if d.regressed]
    assert regressions == ["no-invented-endpoints"], f"unexpected regressions: {regressions}"


def test_unrelated_cases_are_unchanged() -> None:
    diffs = {d.id: d for d in compare()}
    assert diffs["api-tests-json"].note == "unchanged"
    assert diffs["bug-report"].note == "unchanged"
