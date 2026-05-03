import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)


class TestSimpleInterest:

    def test_basic_calculation(self):
        assert calculate_simple_interest(1000, 10, 2) == 200.0

    def test_another_calculation(self):
        assert calculate_simple_interest(5000, 5, 3) == 750.0

    def test_zero_values(self):
        assert calculate_simple_interest(0, 10, 5) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="неотрицательными"):
            calculate_simple_interest(-100, 10, 2)

class TestCompoundInterest:

    def test_basic_calculation_annual(self):
        assert calculate_compound_interest(1000, 10, 1) == pytest.approx(1100.0)

    def test_basic_calculation_multi_year(self):
        assert calculate_compound_interest(1000, 10, 2) == pytest.approx(1210.0)

    def test_zero_values(self):
        assert calculate_compound_interest(0, 10, 5) == pytest.approx(0.0)

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            calculate_compound_interest(-500, 10, 2)



class TestCalculateTax:

    def test_basic_tax(self):
        assert calculate_tax(1000, 13) == pytest.approx(130.0)

    def test_another_tax(self):
        assert calculate_tax(50000, 20) == pytest.approx(10000.0)

    def test_zero_values(self):
        assert calculate_tax(0, 13) == pytest.approx(0.0)

    def test_invalid_tax_rate_raises(self):
        with pytest.raises(ValueError, match="0 до 100"):
            calculate_tax(1000, 101)