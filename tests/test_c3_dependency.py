"""C3: Missing dependency scenario for Shipyard CI triage."""

import importlib


def test_c3_missing_dependency():
    """Fail because an intentionally nonexistent dependency is unavailable."""
    importlib.import_module("shipyard_c3_intentionally_missing_dependency")
