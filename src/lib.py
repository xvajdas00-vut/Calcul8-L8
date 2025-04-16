##
# @file lib.py
# @brief Logical functions for Calcul8-L8 calculator.
# @author xvajdas00
# @author xtokarm00
# @author xpavlim01
#
import math


##
# @brief Adds two numbers.
# @param a First number
# @param b Second number
# @return Sum of a and b
#
def add(a, b):
    return a + b


##
# @brief Subtracts the second number from the first.
# @param a First number
# @param b Second number
# @return Difference of a and b
#
def subtract(a, b):
    return a - b


##
# @brief Multiplies two numbers.
# @param a First number
# @param b Second number
# @return Product of a and b
#
def multiply(a, b):
    return a * b


##
# @brief Divides the first number by the second.
# @param a Dividend
# @param b Divisor (must not be zero)
# @return Quotient of a and b
# @throws ValueError If divisor is zero
#
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


##
# @brief Computes the remainder of the division of a by b.
# @param a Dividend
# @param b Divisor (must not be zero)
# @return Remainder of a divided by b
# @throws ValueError If divisor is zero
#
def modulo(a, b):
    if b == 0:
        raise ValueError("Cannot perform modulo by zero")
    return a % b


##
# @brief Computes the power of a number.
# @param x Base number
# @param n Exponent (must be a non-negative integer)
# @return x raised to the power of n
#
def exponentiation(x, n):
    if n == 1:
        return x
    else:
        return x * exponentiation(x, n - 1)


##
# @brief Computes the tetration of a number.
# @param x Base number
# @param n Height of tetration (must be a positive integer)
# @return Result of iterated exponentiation (tetration)
#
def tetracion(x, n):
    if n == 1:
        return x
    return exponentiation(x, tetracion(x, n - 1))


##
# @brief Computes the factorial of a number.
# @param n Non-negative integer
# @return Factorial of n (n!)
#
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


##
# @brief Computes the nth root of a number.
# @param a Non-negative number for even root index, any real number for odd root index (base)
# @param n Positive integer (root index)
# @return nth root of a
# @throws ValueError If n is zero or if a is negative and n is even
#
def nth_root(a, n):
    if n == 0:
        raise ValueError("Root index cannot be zero")
    if a < 0 and n % 2 == 0:
        raise ValueError("Cannot compute even root of a negative number")
    if a == 0:
        return 0
    if a < 0:
        return - (abs(a) ** (1 / n))
    return a ** (1 / n)