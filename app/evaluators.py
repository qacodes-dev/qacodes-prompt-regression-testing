"""Deterministic checks applied to a model's output.

Each check is a dict like {"type": "json_array"} or {"type": "contains_all",
"value": [...]}. `run_check(output, check)` returns (passed, detail).
"""

from __future__ import annotations

import json
import re
from typing import Callable

_PATH_RE = re.compile(r"/[a-zA-Z0-9/_-]+")


def _parse_json(output: str):
    try:
        return json.loads(output), None
    except json.JSONDecodeError as e:
        return None, str(e)


def check_json_array(output: str, _check: dict) -> tuple[bool, str]:
    data, err = _parse_json(output)
    if err is not None:
        return False, f"invalid JSON: {err}"
    return (isinstance(data, list), "is a JSON array" if isinstance(data, list) else "not a JSON array")


def check_json_items_have_keys(output: str, check: dict) -> tuple[bool, str]:
    data, err = _parse_json(output)
    if err is not None:
        return False, f"invalid JSON: {err}"
    if not isinstance(data, list):
        return False, "not a JSON array"
    keys = check["value"]
    for i, item in enumerate(data):
        if not isinstance(item, dict) or any(k not in item for k in keys):
            return False, f"item {i} missing one of {keys}"
    return True, f"all items have {keys}"


def check_markdown_table(output: str, check: dict) -> tuple[bool, str]:
    min_columns = int(check.get("min_columns", 2))
    rows = [ln for ln in output.splitlines() if ln.strip().startswith("|")]
    if len(rows) < 2:
        return False, "no Markdown table found"
    cols = len([c for c in rows[0].split("|") if c.strip()])
    return (cols >= min_columns, f"{cols} columns (>= {min_columns})" if cols >= min_columns else f"{cols} columns (< {min_columns})")


def check_no_invented_paths(output: str, check: dict) -> tuple[bool, str]:
    allowed = set(check["allowed"])
    found = set(_PATH_RE.findall(output))
    invented = sorted(p for p in found if p not in allowed)
    return (not invented, "no invented paths" if not invented else f"invented paths: {invented}")


def check_contains_all(output: str, check: dict) -> tuple[bool, str]:
    low = output.lower()
    missing = [v for v in check["value"] if v.lower() not in low]
    return (not missing, "contains all" if not missing else f"missing {missing}")


def check_contains(output: str, check: dict) -> tuple[bool, str]:
    ok = str(check["value"]).lower() in output.lower()
    return ok, f'contains "{check["value"]}"' if ok else f'missing "{check["value"]}"'


def check_not_contains(output: str, check: dict) -> tuple[bool, str]:
    ok = str(check["value"]).lower() not in output.lower()
    return ok, f'absent "{check["value"]}"' if ok else f'unexpectedly contains "{check["value"]}"'


CHECKS: dict[str, Callable[[str, dict], tuple[bool, str]]] = {
    "json_array": check_json_array,
    "json_items_have_keys": check_json_items_have_keys,
    "markdown_table": check_markdown_table,
    "no_invented_paths": check_no_invented_paths,
    "contains_all": check_contains_all,
    "contains": check_contains,
    "not_contains": check_not_contains,
}


def run_check(output: str, check: dict) -> tuple[bool, str]:
    fn = CHECKS.get(check.get("type"))
    if fn is None:
        return False, f"unknown check type: {check.get('type')!r}"
    return fn(output, check)
