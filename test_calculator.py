import pytest
from calculator import Calculator


@pytest.mark.parametrize("a,b,total", [(2, 3, 5), (0, 0, 0), (-4, 3, -1), (0.1, 0.2, 0.3)])
def test_add(a, b, total):
    assert Calculator.add(a, b) == pytest.approx(total)


@pytest.mark.parametrize("a,b,ratio", [(8, 2, 4), (0, 7, 0), (-5, 2, -2.5), (3, -3, -1)])
def test_divide(a, b, ratio):
    assert Calculator.divide(a, b) == pytest.approx(ratio)


@pytest.mark.parametrize("a", [0, 9, -1])
def test_divide_by_zero(a):
    with pytest.raises(ZeroDivisionError, match="Division by zero"):
        Calculator.divide(a, 0)


@pytest.mark.parametrize("n,prime", [
    (-3, False), (0, False), (1, False), (2, True),
    (3, True), (4, False), (49, False), (97, True)
])
def test_prime(n, prime):
    assert Calculator.is_prime_number(n) is prime
