
import tracemalloc


def constant_space(n):
    total = 0

    for i in range(n):
        total += i

    return total


def linear_space(n):
    numbers = []

    for i in range(n):
        numbers.append(i)

    return numbers


def measure_memory(func, n):
    tracemalloc.start()

    result = func(n)

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    return peak / 1024


for n in [1000, 10000, 100000]:
    print(f"Input: {n}")

    print(
        "O(1):",
        measure_memory(constant_space, n),
        "KB"
    )

    print(
        "O(n):",
        measure_memory(linear_space, n),
        "KB"
    )

    print("------------------------")
