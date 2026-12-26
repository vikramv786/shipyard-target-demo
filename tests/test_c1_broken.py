"""C1: Deliberately failing test for Shipyard CI triage."""

from src.payments import calculate_total


def test_c1_broken_payment_total():
    """Expected to fail: deliberately incorrect total."""
    assert calculate_total(100, 10) == -999
