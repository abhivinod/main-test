"""Unit tests for the calculator module."""

import unittest
from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):
    """Test cases for all calculator operations."""

    def test_add_positive_integers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_add_mixed_signs(self):
        self.assertEqual(add(-2, 3), 1)

    def test_add_floats(self):
        self.assertAlmostEqual(add(1.5, 2.5), 4.0)

    def test_add_zero(self):
        self.assertEqual(add(0, 5), 5)
        self.assertEqual(add(5, 0), 5)

    def test_subtract_positive_integers(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-5, -3), -2)

    def test_subtract_mixed_signs(self):
        self.assertEqual(subtract(-5, 3), -8)

    def test_subtract_floats(self):
        self.assertAlmostEqual(subtract(5.5, 2.5), 3.0)

    def test_subtract_zero(self):
        self.assertEqual(subtract(5, 0), 5)
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply_positive_integers(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_negative_numbers(self):
        self.assertEqual(multiply(-3, -4), 12)

    def test_multiply_mixed_signs(self):
        self.assertEqual(multiply(-3, 4), -12)

    def test_multiply_floats(self):
        self.assertAlmostEqual(multiply(1.5, 2.0), 3.0)

    def test_multiply_zero(self):
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)

    def test_divide_positive_integers(self):
        self.assertEqual(divide(10, 2), 5.0)

    def test_divide_negative_numbers(self):
        self.assertEqual(divide(-10, -2), 5.0)

    def test_divide_mixed_signs(self):
        self.assertEqual(divide(-10, 2), -5.0)

    def test_divide_floats(self):
        self.assertAlmostEqual(divide(7.5, 2.5), 3.0)

    def test_divide_by_zero_raises_error(self):
        with self.assertRaises(ZeroDivisionError) as context:
            divide(10, 0)
        self.assertIn("Division by zero is not allowed", str(context.exception))

    def test_divide_by_zero_float_raises_error(self):
        with self.assertRaises(ZeroDivisionError) as context:
            divide(10, 0.0)
        self.assertIn("Division by zero is not allowed", str(context.exception))


if __name__ == "__main__":
    unittest.main()