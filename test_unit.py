"""Unit test for the telecom tax calculator (Step B of the pipeline)."""

from app import calculate_telecom_tax


def test_calculate_telecom_tax_returns_ten_percent_of_amount():
    assert calculate_telecom_tax(150.0) == 15.0
