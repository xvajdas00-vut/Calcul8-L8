##
# @file tests_lib.py
# @brief Tests for the Calcul8-L8 calculator mathematical library (lib.py).
# (Tests can be run from the "src" folder with "python -m tests.tests_lib")

import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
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
        print("test_add : was successful")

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
        print("test_subtract : was successful")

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
        print("test_multiply : was successful")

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
        print("test_divide : was successful")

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
        print("test_modulo : was successful")

    # @fn test_exponentiation
    # @brief Tests the exponentiation function.
    # @test Verifies exponentiation with positive, negative, zero, and one as base or exponent.
    # @details Checks if exponentiation(x, n) correctly returns x^n for various inputs.
    def test_exponentiation(self):
        self.assertEqual(exponentiation(5, 1), 5)
        self.assertEqual(exponentiation(-2, 3), -8)
        self.assertEqual(exponentiation(0, 5), 0)
        self.assertEqual(exponentiation(3, 2), 9)
        self.assertEqual(exponentiation(1, 10), 1)
        self.assertEqual(exponentiation(2, 3), 8)
        print("test_exponentiation : was successful")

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
        print("test_factorial : was successful")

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
        print("test_nth_root : was successful")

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
        print("test_nth_root : was successful")

 ##
    # @fn test_sinus
    # @brief Tests the sinus function.
    # @test Verifies sinus for various angles including negative, zero, and positive values.
    # @details Checks if sinus(x) correctly calculates sin(x) using Taylor series expansion.
    #
    def test_sinus(self):
        self.assertAlmostEqual(sinus(0), 0)
        self.assertAlmostEqual(sinus(math.pi/2), 1)
        self.assertAlmostEqual(sinus(8*math.pi), 0)
        self.assertAlmostEqual(sinus(math.pi), 0)
        self.assertAlmostEqual(sinus(44*math.pi/4), math.sin(44*math.pi/4))
        print("test_sinus : was successful")

    ##
    # @fn test_cosinus
    # @brief Tests the cosinus function.
    # @test Verifies cosinus for various angles including negative, zero, and positive values.
    # @details Checks if cosinus(x) correctly calculates cos(x) using Taylor series expansion.
    #
    def test_cosinus(self):
        self.assertAlmostEqual(cosinus(0), 1)
        self.assertAlmostEqual(cosinus(math.pi/2), 0)
        self.assertAlmostEqual(cosinus(8*math.pi), 1)
        self.assertAlmostEqual(cosinus(math.pi), -1)
        self.assertAlmostEqual(cosinus(44*math.pi/4), math.cos(44*math.pi/4))
        print("test_cosinus : was successful")
    ##
    # @fn test_tangens
    # @brief Tests the tangens function.
    # @test Verifies tangens for various angles including 0, pi/4, pi/2 and undefined angles.
    # @details Checks if tangens(x) correctly calculates tan(x) and raises an exception when cosine is too close to zero.
    #
    def test_tangens(self):
        self.assertAlmostEqual(tangens(math.pi/4), 1)
        self.assertAlmostEqual(tangens(0), 0)
        self.assertAlmostEqual(tangens(math.pi/3), math.sqrt(3),places=5)
        with self.assertRaises(ValueError):
            tangens(math.pi/2)  # Undefined tangens
        print("test_tangens : was successful")

    ##
    # @fn test_cotanges
    # @brief Tests the cotanges function.
    # @test Verifies cotanges for various angles including undefined cases.
    # @details Checks if cotanges(x) correctly calculates cot(x) and raises an exception when tangens is too close to zero.
    #
    def test_cotanges(self):
        self.assertAlmostEqual(cotanges(math.pi/4), 1)
        self.assertAlmostEqual(cotanges(math.pi/3), 1 / (math.sqrt(3)),places=6)
        with self.assertRaises(ValueError):
            cotanges(math.pi/2)  # Undefined cotanges
        print("test_cotangens : was successful")

    ##
    # @fn test_e_fun
    # @brief Tests the e_fun function.
    # @test Verifies e_fun.
    # @details Checks if e_fun() correctly calculates e using a series expansion.
    #
    def test_e_fun(self):
        self.assertAlmostEqual(e_fun() , math.e)
        print("test_e_fun : was successful")

    ##
    # @fn test_pi_fun
    # @brief Tests the pi_fun function.
    # @test Verifies pi_fun.
    # @details Checks if pi_fun() correctly approximates pi using the Leibniz series.
    #
    def test_pi_fun(self):
        self.assertAlmostEqual(pi_fun() ,math.pi)
        print("test_pi_fun : was successful")
    ##
    # @fn test_ln
    # @brief Tests the ln function.
    # @test Verifies ln for positive values and checks error for non-positive x.
    # @details Checks if ln(x) correctly calculates the natural logarithm using Newton's method.
    #
    def test_ln(self):
        self.assertAlmostEqual(ln(math.e), 1)
        self.assertAlmostEqual(ln(1), 0)
        self.assertAlmostEqual(ln(2), math.log(2))
        self.assertNotEqual(ln(2), -50)
        with self.assertRaises(ValueError):
            ln(-51)  # Not defined ln
        with self.assertRaises(ValueError):
            ln(0)  # Not defined ln
        print("test_ln : was successful")

    ##
    # @fn test_log
    # @brief Tests the log function for arbitrary base.
    # @test Verifies log for various bases and numbers.
    # @details Checks if log(base, num) correctly calculates log base of num using natural logs.
    #
    def test_log(self):
        self.assertAlmostEqual(log(6, 36), 2)
        self.assertAlmostEqual(log(100, 100), 1)
        self.assertAlmostEqual(log(2, 64), 6)

        self.assertAlmostEqual(log(4, (4**5)), 5)
        self.assertAlmostEqual(log(5, (5**5)), 5)
        with self.assertRaises(ValueError):
            log(1, 43)  # Base cannot be 1
        with self.assertRaises(ValueError):
            log(0, 23)  # Invalid base
        print("test_log : was successful")  

# @brief Entry point for running the unit tests.
# @details Executes all test cases in TestMathLibrary when the script is run directly.
if __name__ == '__main__':
    unittest.main()