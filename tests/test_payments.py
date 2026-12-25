from decimal import Decimal

import pytest

from src.payments import (
    apply_refund,
    calculate_fee,
    calculate_total,
    is_valid_payment,
)


def test_calculate_fee():
    assert calculate_fee(Decimal("100.00")) == Decimal("2.50")


def test_fee_rounding():
    assert calculate_fee(Decimal("10.00")) == Decimal("0.25")


def test_negative_amount_raises_error():
    with pytest.raises(ValueError):
        calculate_fee(Decimal("-10.00"))


def test_calculate_total():
    assert calculate_total(Decimal("100.00")) == Decimal("102.50")


def test_valid_payment():
    assert is_valid_payment(Decimal("50.00")) is True


def test_zero_payment_is_invalid():
    assert is_valid_payment(Decimal("0.00")) is False


def test_apply_refund():
    assert apply_refund(
        Decimal("100.00"), Decimal("25.00")
    ) == Decimal("75.00")


def test_refund_exceeding_amount_raises_error():
    with pytest.raises(ValueError):
        apply_refund(Decimal("100.00"), Decimal("150.00"))