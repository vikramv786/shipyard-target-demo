from decimal import ROUND_HALF_UP, Decimal


def calculate_fee(amount: Decimal, rate: Decimal = Decimal("0.025")) -> Decimal:
    """Calculate a payment processing fee."""
    if amount < 0:
        raise ValueError("Amount cannot be negative")

    return (amount * rate).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )


def calculate_total(amount: Decimal) -> Decimal:
    """Return the payment amount including its processing fee."""
    return amount + calculate_fee(amount)


def is_valid_payment(amount: Decimal) -> bool:
    """Check whether a payment amount is valid."""
    return amount > 0


def apply_refund(amount: Decimal, refund: Decimal) -> Decimal:
    """Calculate the remaining amount after a refund."""
    if refund < 0 or refund > amount:
        raise ValueError("Invalid refund amount")

    return amount - refund