"""The Model interface the runner drives.

`complete(task, payload)` returns the model's output for a prompt task. The default
models are deterministic mocks so the suite runs offline. To test a real model,
implement this Protocol over your provider (see docs/architecture.md).
"""

from __future__ import annotations

from typing import Protocol


class Model(Protocol):
    name: str

    def complete(self, task: str, payload: dict) -> str:
        ...


def get_model(name: str = "baseline") -> Model:
    from .mock_models import MockModel

    # "candidate" simulates a model update that introduced a regression.
    return MockModel(name=name, regress=(name == "candidate"))
