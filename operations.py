
import math

sizes = [
    10,
    100,
    1000,
    10000,
    100000,
    1000000
]

for n in sizes:

    print(f"\nInput size: {n:,}")
    print("-" * 50)

    print(f"O(1)       : {1:,}")
    print(f"O(log n)   : {int(math.log2(n)):,}")
    print(f"O(n)       : {n:,}")
    print(f"O(n log n) : {int(n * math.log2(n)):,}")
    print(f"O(n^2)     : {n ** 2:,}")

    # So chu so cua 2^n
    exp_digits = int(n * math.log10(2)) + 1

    # So chu so cua n!
    factorial_digits = int(
        math.lgamma(n + 1) / math.log(10)
    ) + 1

    print(f"O(2^n)     : {exp_digits:,} digits")
    print(f"O(n!)      : {factorial_digits:,} digits")
