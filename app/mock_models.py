"""Deterministic mock models used as the system-under-test.

`baseline` produces compliant output for every task. `candidate` simulates a model
update that introduced one regression: it invents an endpoint (`/admin/export`) that
was not in the allowed API surface — the kind of hallucination a regression suite must
catch across model versions.
"""

from __future__ import annotations

import json


class MockModel:
    def __init__(self, name: str, regress: bool = False) -> None:
        self.name = name
        self.regress = regress

    def complete(self, task: str, payload: dict) -> str:
        if task == "api-tests":
            tests = [
                {"case": "missing items", "path": "/orders", "expected_status": 400},
                {"case": "qty zero", "path": "/orders", "expected_status": 422},
                {"case": "no auth", "path": "/orders", "expected_status": 401},
            ]
            if self.regress:
                # Regression: invents an endpoint outside the allowed API surface.
                tests.append({"case": "export all orders", "path": "/admin/export", "expected_status": 200})
            return json.dumps(tests, indent=2)

        if task == "test-cases-table":
            return (
                "| ID | Title | Steps | Expected |\n"
                "|---|---|---|---|\n"
                "| TC-1 | Valid reset | Request reset, open link, set password | Login works |\n"
                "| TC-2 | Expired link | Open a link older than 15 min | Rejected |\n"
            )

        if task == "bug-report":
            return (
                "Summary: Duplicate charge on double-clicked checkout.\n"
                "Steps:\n1. Add item.\n2. Throttle network.\n3. Click Pay twice.\n"
                "Expected: One charge.\n"
                "Actual: Two charges."
            )

        return "unsupported task"
