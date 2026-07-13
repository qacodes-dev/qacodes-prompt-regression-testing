"""A framework for testing prompt output for regressions.

Runs JSON test cases against a model (deterministic mock models ship here),
checks output format, structure, and content compliance, and compares model
versions to catch behaviour changes after a model update.
"""

from .runner import run_suite, compare, CaseResult

__all__ = ["run_suite", "compare", "CaseResult"]
