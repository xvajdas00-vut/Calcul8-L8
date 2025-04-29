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
def add(a: float, b: float) -> float:
    return a + b


##
# @brief Subtracts the second number from the first.
# @param a First number
# @param b Second number
# @return Difference of a and b
#
def subtract(a: float, b: float) -> float:
    return a - b


##
# @brief Multiplies two numbers.
# @param a First number
# @param b Second number
# @return Product of a and b
#
def multiply(a: float, b: float) -> float:
    return a * b


##
# @brief Divides the first number by the second.
# @param a Dividend
# @param b Divisor (must not be zero)
# @return Quotient of a and b
# @throws ValueError If divisor is zero
#
def divide(a: float, b: float) -> float:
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
def modulo(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot perform modulo by zero")
    return a % b


##
# @brief Computes the power of a number.
# @param x Base number
# @param n Exponent (must be a non-negative integer)
# @return x raised to the power of n
#
def exponentiation(x: float, n: int) -> float:
    if n < 0:
        return 1 / exponentiation(x, -n)
    if n == 0:
        return 1
    if n == 1:
        return x
    if n % 2 == 0:  # ← check n, not x
        half = exponentiation(x, n // 2)
        return half * half
    else:
        half = exponentiation(x, (n - 1) // 2)
        return x * half * half


##
# @brief Computes the tetration of a number.
# @param x Base number
# @param n Height of tetration (must be a positive integer)
# @return Result of iterated exponentiation (tetration)
#
def tetracion(x: float, n: int):
    if n == 1:
        return x
    return exponentiation(x, tetracion(x, n - 1))


##
# @brief Computes the factorial of a number.
# @param n Non-negative integer
# @return Factorial of n (n!)
#
def factorial(n: int) -> int:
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
def nth_root(a: float, n: float) -> float:
    if n == 0:
        raise ValueError("Root index cannot be zero")
    if a < 0 and n % 2 == 0:
        raise ValueError("Cannot compute even root of a negative number")
    if a == 0:
        return 0
    if a < 0:
        return -(abs(a) ** (1 / n))
    return a ** (1 / n)


##
# @brief Computes the sine of an angle using the Taylor series approximation.
# @param x Angle in radians.
# @return Sine of x, rounded to 6 decimal places.
#
def sinus(x: float) -> float:
    x = x % (2 * math.pi)
    if x > math.pi:
        x -= 2 * math.pi
    result = 0
    sign = 1
    for i in range(10):
        value = (x ** (2 * i + 1)) / factorial(2 * i + 1)
        result += sign * value
        sign *= -1
    return round(result, 6)


##
# @brief Computes the cosine of an angle using the Taylor series approximation.
# @param x Angle in radians.
# @return Cosine of x, rounded to 6 decimal places.
#
def cosinus(x: float) -> float:
    x = x % (2 * math.pi)
    if x > math.pi:
        x -= 2 * math.pi
    result = 0
    sign = 1
    for i in range(10):
        value = (x ** (2 * i)) / factorial(2 * i)
        result += sign * value
        sign *= -1
    return round(result, 6)


##
# @brief Computes the tangent of an angle as the ratio of sine to cosine.
# @param x Angle in radians.
# @return Tangent of x.
# @raises ValueError if cosine is too close to zero (undefined tangent).
#
def tangens(x: float) -> float:
    cosx = cosinus(x)
    if abs(cosx) < 1e-5:
        raise ValueError("Tangent undefined for angles where cosine is zero")
    return sinus(x) / cosx


##
# @brief Computes the cotangent of an angle as the reciprocal of tangent.
# @param x Angle in radians.
# @return Cotangent of x.
# @raises ValueError if tangent is zero (undefined cotangent).
#
def cotanges(x: float) -> float:
    tg = tangens(x)
    if abs(tg) < 1e-5:
        raise ValueError("Cotangent undefined for angles where tangent is zero")
    return 1 / tg


##
# @brief Computes the exponential function e using a Taylor series expansion.
# @return Approximation of e (Euler's number).
#
def e_fun():
    result = 1
    value = 1
    for i in range(1, 30):
        value *= 1 / i
        result += value
    return result

##
# @brief Computes the value of pi using the Leibniz series.
# @return Approximation of pi.
#
def pi_fun():
    return 16 * math.atan(1/5) - 4 * math.atan(1/239)


##
# @brief Computes the natural logarithm (ln) of a positive number using Newton-Raphson.
# @param x Value to compute ln for (must be > 0).
# @return Approximation of ln(x).
# @raises ValueError if x <= 0.
#
def ln(x: float) -> float:
    if x <= 0:
        raise ValueError("ln is undefined for x <= 0")

    y = math.log(x)

    for i in range(100):
        y = y - (e_fun()**y - x) / e_fun()**y
    return y


##
# @brief Computes the logarithm of a number with a given base using natural logs.
# @param base The base of the logarithm (must be > 0 and != 1).
# @param num The number to compute the logarithm for (must be > 0).
# @return log_base(num), rounded to 6 decimal places.
# @raises ValueError for invalid base or num.
#
def log(base: float, num: float) -> float:
    if base <= 0 or base == 1:
        raise ValueError("Base must be positive without one")
    if num <= 0:
        raise ValueError("Number must be positive")
    return round(ln(num) / ln(base), 8)
