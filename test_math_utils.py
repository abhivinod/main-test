from math_utils import add, factorial


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative_and_positive():
    assert add(-1, 1) == 0


def test_add_zeros():
    assert add(0, 0) == 0


def test_add_floats():
    assert add(1.5, 2.5) == 4.0


def test_factorial_zero():
    assert factorial(0) == 1


def test_factorial_one():
    assert factorial(1) == 1


def test_factorial_five():
    assert factorial(5) == 120


def test_factorial_ten():
    assert factorial(10) == 3628800


def test_factorial_negative_raises_valueerror():
    try:
        factorial(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError for negative input")
