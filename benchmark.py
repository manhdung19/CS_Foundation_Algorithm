
import time
import matplotlib.pyplot as plt

from algorithms import (
    get_first,
    print_all,
    print_pairs,
    calculate,
    calculate_5,
    linearithmic,
    exponential,
    factorial_work
)

# So phan tu thuc te trong mang
sizes = [
    2,
    5,
    8,
    10,
    15,
    20,
    100,
    1000,
    10000,
    100000,
    1000000
]

# Ten, thuat toan, kich thuoc toi da
algorithms = [
    ("Bai 1 - O(1)", get_first, 1000000),
    ("Bai 2 - O(n)", print_all, 1000000),
    ("Bai 3 - O(n^2)", print_pairs, 4000),
    ("Bai 4 - O(log n)", calculate, 1000000),
    ("Bai 5 - O(n)", calculate_5, 1000000),
    ("Bai 6 - O(n log n)", linearithmic, 1000000),
    ("Bai 7 - O(2^n)", exponential, 20),
    ("Bai 8 - O(n!)", factorial_work, 9)
]


def measure(func, arr):
    start = time.perf_counter()

    func(arr)

    end = time.perf_counter()

    return end - start


plt.figure(figsize=(12, 7))

for name, func, max_size in algorithms:

    times = []
    valid_sizes = []

    print(f"\n{name}")
    print("-" * 50)

    for n in sizes:

        if n > max_size:
            continue

        # Tao mang thuc te gom n phan tu
        arr = list(range(n))

        # Do thoi gian xu ly mang
        elapsed = measure(func, arr)

        valid_sizes.append(len(arr))
        times.append(elapsed)

        print(
            f"Array size: {len(arr):>10,} | "
            f"Time: {elapsed:.9f}s"
        )

    plt.plot(
        valid_sizes,
        times,
        marker="o",
        label=name
    )

plt.title("Big O - Array Size Benchmark")
plt.xlabel("Number of elements in array")
plt.ylabel("Execution time (seconds)")

plt.xscale("log")
plt.yscale("log")

plt.legend()
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()
plt.show()
