"""Basic calculator module providing arithmetic operations.

This module provides add, subtract, multiply, and divide functions
for performing basic arithmetic on numeric inputs (int or float).
"""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers.

    Args:
        a: First number (int or float).
        b: Second number (int or float).

    Returns:
        The sum of a and b.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers.

    Args:
        a: First number (int or float).
        b: Second number (int or float).

    Returns:
        The difference of a and b.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers.

    Args:
        a: First number (int or float).
        b: Second number (int or float).

    Returns:
        The product of a and b.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers.

    Args:
        a: Dividend (int or float).
        b: Divisor (int or float).

    Returns:
        The quotient of a divided by b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed")
    return a / b
