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