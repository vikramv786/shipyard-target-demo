"""Small, deterministic payment discount calculation."""


def calculate_discounted_total(amount: float, discount_percent: float) -> float:
    """Return the amount after a discount between 0 and 100 percent."""
    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount percentage must be between 0 and 100.")

    return round(amount * (1 - discount_percent / 100), 2)
