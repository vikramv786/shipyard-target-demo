"""C2: Simulated flaky test for Shipyard CI triage."""

import os
from pathlib import Path


def test_c2_flaky_behavior():
    """Fail on first execution, pass when retried in the same workspace."""
    marker = Path(".c2_flaky_marker")

    if not marker.exists():
        marker.write_text("first attempt failed", encoding="utf-8")
        assert False, "C2 simulated transient failure"

    assert marker.read_text(encoding="utf-8") == "first attempt failed"
