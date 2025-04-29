# @file stddev.py
# @brief Calculates the standard deviation of numbers provided via standard input.
# Can be run by "python3 stddev.py < data.txt" or "make stddev"

import sys
from lib import *

# @brief Reads numbers from standard input and returns them as a list of floats.
#
# @return List of floating-point numbers read from input.
def read_input_numbers():
    numbers = []
    for line in sys.stdin:
        for num in line.split():
            numbers.append(float(num))
    return numbers

# @brief Calculates the mean of a list of numbers.
#
# @param numbers List of floating-point numbers.
# @return Mean value of the numbers.
def calculate_mean(numbers):
    N = len(numbers)
    sum_x = 0.0
    for x in numbers:
        sum_x = add(sum_x, x)
    return divide(sum_x, float(N))

# @brief Calculates the sample variance of a list of numbers.
#
# @param numbers List of floating-point numbers.
# @param mean Mean value of the numbers.
# @return Sample variance.
def calculate_variance(numbers, mean):
    N = len(numbers)
    sum_squares = 0.0
    for x in numbers:
        sum_squares = add(sum_squares, multiply(x, x))
    mean_square_term = multiply(float(N), multiply(mean, mean))
    return divide(subtract(sum_squares, mean_square_term), float(N - 1))

# @brief Calculates the standard deviation from variance.
#
# @param variance Sample variance of the numbers.
# @return Standard deviation.
def calculate_stddev(variance):
    return nth_root(variance, 2.0)

# @brief Main function to calculate and print the standard deviation of input numbers.
#
# Reads numbers from standard input, calculates their standard deviation,
# and prints the result with 4 decimal places.
def main():
    numbers = read_input_numbers()
    
    if len(numbers) < 2:
        print("Need at least 2 numbers to calculate standard deviation")
        return
    
    mean = calculate_mean(numbers)
    variance = calculate_variance(numbers, mean)
    stddev = calculate_stddev(variance)
    
    print(f"{stddev:.4f}")

if __name__ == "__main__":
    main()