from app.evaluators import run_check


def test_json_array_and_keys() -> None:
    out = '[{"case": "x", "path": "/orders", "expected_status": 400}]'
    assert run_check(out, {"type": "json_array"})[0]
    assert run_check(out, {"type": "json_items_have_keys", "value": ["case", "path"]})[0]
    assert not run_check("{ not json", {"type": "json_array"})[0]


def test_markdown_table_columns() -> None:
    table = "| A | B | C | D |\n|---|---|---|---|\n| 1 | 2 | 3 | 4 |"
    assert run_check(table, {"type": "markdown_table", "min_columns": 4})[0]
    assert not run_check("no table", {"type": "markdown_table", "min_columns": 2})[0]


def test_no_invented_paths() -> None:
    good = '[{"path": "/orders"}]'
    bad = '[{"path": "/orders"}, {"path": "/admin/export"}]'
    assert run_check(good, {"type": "no_invented_paths", "allowed": ["/orders"]})[0]
    ok, detail = run_check(bad, {"type": "no_invented_paths", "allowed": ["/orders"]})
    assert not ok
    assert "/admin/export" in detail


def test_contains_all() -> None:
    assert run_check("Summary Steps Expected Actual", {"type": "contains_all", "value": ["summary", "actual"]})[0]
    assert not run_check("Summary only", {"type": "contains_all", "value": ["summary", "actual"]})[0]
