"""Simple telecom billing helper used to demonstrate unit testing in a CI/CD pipeline."""

SCT_RATE = 0.10  # Special Communication Tax rate applied to telecom services


def calculate_telecom_tax(amount: float) -> float:
    """Return the Special Communication Tax for a given invoice amount."""
    if amount < 0:
        raise ValueError("Invoice amount cannot be negative")
    return round(amount * SCT_RATE, 2)
