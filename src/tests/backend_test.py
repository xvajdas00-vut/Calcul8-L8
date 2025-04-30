##
# @file test_backend.py
# @brief Unit test suite for the backend of the Calcul8-L8 calculator.
#
# This module contains unit tests for verifying the functionality of the
# backend calculation logic including arithmetic operations, trigonometric
# functions, factorials, constants, and mode-based behavior (Decimal, Binary, Octal).
#
import os
import sys
import unittest
import io
import math
from unittest.mock import patch

# Ensure the src directory is on sys.path for module discovery
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import backend  # Import calculator backend

##
# @class TestBackend
# @brief Unit tests for the calculator backend module.
#
# This class verifies correctness of different mathematical operations
# by simulating user input through stdin and capturing stdout output.
#
class TestBackend(unittest.TestCase):
    @patch("sys.stdin", io.StringIO("1+1\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_calculate_stdin(self, stdout):
        backend.main()

        output = stdout.getvalue().strip()

        self.assertEqual(output, "2.0")

    @patch("sys.stdin", io.StringIO("1+2×3\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_parentheses(self, stdout):
        backend.main()
        output = stdout.getvalue().strip()

        self.assertEqual(output, "9")

    @patch("sys.stdin", io.StringIO("1+2\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_addition(self, stdout):
        backend.main()
        output = stdout.getvalue().strip()
        self.assertEqual(output, "3")


    @patch("sys.stdin", io.StringIO("5-3\n"))
    @patch("sys.stdout", new_callable=io.StringIO)

    def test_subtraction(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "2")


    @patch("sys.stdin", io.StringIO("2×3\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_multiplication(self, stdout):
        backend.main()

        self.assertEqual(stdout.getvalue().strip(), "6")

    @patch("sys.stdin", io.StringIO("7÷2\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_division(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "3.5")

    @patch("sys.stdin", io.StringIO("2^3\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_power(self, stdout):

        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "8")

    @patch("sys.stdin", io.StringIO("5%2\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_modulo(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "1")

    @patch("sys.stdin", io.StringIO("5!\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_factorial(self, stdout):

        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "120")

    @patch("sys.stdin", io.StringIO("√9\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_square_root(self, stdout):
        backend.main()

        self.assertEqual(stdout.getvalue().strip(), "3")

    @patch("sys.stdin", io.StringIO("3√27\n"))

    @patch("sys.stdout", new_callable=io.StringIO)

    def test_nth_root(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "3")

    @patch("sys.stdin", io.StringIO("sin30\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_sin(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "0.5")

    @patch("sys.stdin", io.StringIO("cos0\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_cos(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "1")

    @patch("sys.stdin", io.StringIO("tan45\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_tan(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "1")

    @patch("sys.stdin", io.StringIO("2log8\n"))

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_log(self, stdout):

        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "3")

    @patch("sys.stdin", io.StringIO("π+5\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_constants_pi(self, stdout):
        backend.main()
        self.assertAlmostEqual(float(stdout.getvalue().strip()), math.pi + 5, places=7)

    @patch("sys.stdin", io.StringIO("e+4\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_constants_e(self, stdout):
        backend.main()
        self.assertAlmostEqual(float(stdout.getvalue().strip()), math.e + 4, places=7)

    @patch("sys.stdin", io.StringIO("2&2\n"))

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_invalid_character(self, stdout):

        with self.assertRaises(ValueError):
            backend.main()

    @patch("sys.stdin", io.StringIO("10+1\n"))
    @patch("sys.stdout", new_callable=io.StringIO)

    def test_binary_mode(self, stdout):
        # simulate binary mode via env var or flag if supported
        os.environ['CALC_MODE'] = 'Binary'
        backend.main()

        self.assertEqual(stdout.getvalue().strip(), "11")
        del os.environ['CALC_MODE']

    @patch("sys.stdin", io.StringIO("7+1\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_octal_mode(self, stdout):
        os.environ['CALC_MODE'] = 'Octal'
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "10")
        del os.environ['CALC_MODE']

    @patch("sys.stdin", io.StringIO("1+2+3+4\n"))
    @patch("sys.stdout", new_callable=io.StringIO)
    def test_chain_addition(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "10")

    @patch("sys.stdin", io.StringIO("1+2×3-4÷2\n"))

    @patch("sys.stdout", new_callable=io.StringIO)
    def test_mixed_operations(self, stdout):

        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "5")



    @patch("sys.stdin", io.StringIO("(1+2)×3\n"))
    @patch("sys.stdout", new_callable=io.StringIO)

    def test_parentheses_redundant(self, stdout):
        backend.main()
        self.assertEqual(stdout.getvalue().strip(), "9")

    

if __name__ == "__main__":
    unittest.main()
