"""Tests for the R5 safe feature."""

import pytest

from src.discounts import calculate_discounted_total


def test_standard_discount():
    assert calculate_discounted_total(100, 20) == 80.0


def test_no_discount():
    assert calculate_discounted_total(100, 0) == 100.0


def test_full_discount():
    assert calculate_discounted_total(100, 100) == 0.0


def test_rejects_negative_amount():
    with pytest.raises(ValueError):
        calculate_discounted_total(-10, 20)


def test_rejects_invalid_discount():
    with pytest.raises(ValueError):
        calculate_discounted_total(100, 120)
