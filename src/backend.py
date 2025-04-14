from . import lib as math  # Our math library
import sys


def calculate_stddev(numbers):
    n = len(numbers)
    if n < 2:
        raise ValueError(
            "Pro výpočet směrodatné odchylky jsou potřeba alespoň dvě čísla."
        )
    mean = sum(numbers) / n
    variance = sum((x - mean) ** 2 for x in numbers) / (n - 1)
    return math.square_root(variance)


def main():
    try:
        # Čtení dat ze standardního vstupu
        data = sys.stdin.read()
        numbers = list(map(float, data.split()))
        result = calculate_stddev(numbers)
        print(result)

    except Exception as e:
        print(f"Chyba: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
