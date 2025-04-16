##
# @file tests_lib.py
# @brief Tests for the Calcul8-L8 calculator mathematical library (lib.py).
# @author xvajdas00

import unittest
from lib import *

# @class TestMathLibrary
# @brief Unit test class for testing mathematical functions in lib.py.
class TestMathLibrary(unittest.TestCase):
    # @fn test_add
    # @brief Tests the add function.
    # @test Verifies addition with positive, negative, zero, and floating-point numbers.
    # @details Checks if add(a, b) correctly returns a + b for various input combinations.
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
        self.assertAlmostEqual(add(2.5, 3.7), 6.2)
        self.assertEqual(add(-5, -3), -8)

    # @fn test_subtract
    # @brief Tests the subtract function.
    # @test Verifies subtraction with positive, negative, zero, and floating-point numbers.
    # @details Checks if subtract(a, b) correctly returns a - b for various input combinations.
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(3, 5), -2)
        self.assertEqual(subtract(0, 0), 0)
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3)
        self.assertEqual(subtract(-2, -3), 1)

    # @fn test_multiply
    # @brief Tests the multiply function.
    # @test Verifies multiplication with positive, negative, zero, and floating-point numbers.
    # @details Checks if multiply(a, b) correctly returns a * b for various input combinations.
    def test_multiply(self):
        self.assertEqual(multiply(2, 3), 6)
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(0, 5), 0)
        self.assertAlmostEqual(multiply(2.5, 2.0), 5.0)
        self.assertEqual(multiply(-4, -3), 12)

    # @fn test_divide
    # @brief Tests the divide function.
    # @test Verifies division with positive, negative, zero, and floating-point numbers, including division by zero.
    # @details Checks if divide(a, b) correctly returns a / b and raises ValueError for b = 0.
    def test_divide(self):
        self.assertEqual(divide(6, 2), 3)
        self.assertEqual(divide(-6, 2), -3)
        self.assertAlmostEqual(divide(5, 2), 2.5)
        self.assertEqual(divide(0, 5), 0)
        with self.assertRaises(ValueError):
            divide(5, 0)

    # @fn test_modulo
    # @brief Tests the modulo function.
    # @test Verifies modulo with positive, negative, zero, and invalid divisors.
    # @details Checks if modulo(a, b) correctly returns a % b and raises ValueError for b = 0.
    def test_modulo(self):
        self.assertEqual(modulo(7, 3), 1)
        self.assertEqual(modulo(10, 4), 2)
        self.assertEqual(modulo(-7, 3), 2)
        self.assertEqual(modulo(0, 5), 0)
        with self.assertRaises(ValueError):
            modulo(5, 0)

    # @fn test_exponentiation
    # @brief Tests the exponentiation function.
    # @test Verifies exponentiation with positive, negative, zero, and one as base or exponent.
    # @details Checks if exponentiation(x, n) correctly returns x^n for various inputs.
    def test_exponentiation(self):
        self.assertEqual(exponentiation(2, 3), 8)
        self.assertEqual(exponentiation(5, 1), 5)
        self.assertEqual(exponentiation(3, 2), 9)
        self.assertEqual(exponentiation(-2, 3), -8)
        self.assertEqual(exponentiation(0, 5), 0)
        self.assertEqual(exponentiation(1, 10), 1)

    # @fn test_tetracion
    # @brief Tests the tetracion function.
    # @test Verifies tetration with various bases and heights.
    # @details Checks if tetracion(x, n) correctly computes iterated exponentiation (x^^n).
    def test_tetracion(self):
        self.assertEqual(tetracion(2, 1), 2)
        self.assertEqual(tetracion(2, 2), 4)  # 2^2
        self.assertEqual(tetracion(2, 3), 16)  # 2^(2^2)
        self.assertEqual(tetracion(3, 2), 27)  # 3^3
        self.assertEqual(tetracion(1, 5), 1)

    # @fn test_factorial
    # @brief Tests the factorial function.
    # @test Verifies factorial for zero, positive integers, and negative inputs.
    # @details Checks if factorial(n) correctly returns n! and raises RecursionError for negative n.
    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(3), 6)
        with self.assertRaises(RecursionError):
            factorial(-1)

    # @fn test_nth_root
    # @brief Tests the nth_root function.
    # @test Verifies nth root for positive, negative, zero, and invalid inputs.
    # @details Checks if nth_root(a, n) correctly computes a^(1/n), handles negative a for odd n, and raises ValueError for invalid cases.
    def test_nth_root(self):
        self.assertAlmostEqual(nth_root(16, 2), 4.0)  # Square root
        self.assertAlmostEqual(nth_root(8, 3), 2.0)   # Cube root
        self.assertAlmostEqual(nth_root(100, 2), 10.0)
        self.assertAlmostEqual(nth_root(0, 5), 0.0)
        self.assertAlmostEqual(nth_root(1, 10), 1.0)
        with self.assertRaises(ValueError):
            nth_root(-16, 2)  # Even root of negative
        with self.assertRaises(ValueError):
            nth_root(16, 0)   # Zero root index
        self.assertAlmostEqual(nth_root(-8, 3), -2.0)  # Odd root of negative

# @brief Entry point for running the unit tests.
# @details Executes all test cases in TestMathLibrary when the script is run directly.
if __name__ == '__main__':
    unittest.main()