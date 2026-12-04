
import time
import matplotlib.pyplot as plt

from algorithms import linearithmic

sizes = [
    10_000,
    100_000,
    500_000,
    1_000_000,
    2_000_000,
    5_000_000,
    10_000_000_000
]

times = []

for n in sizes:
    arr = range(n)

    print(f"Testing array size: {n:,}", flush=True)

    start = time.perf_counter()

    linearithmic(arr)

    end = time.perf_counter()

    elapsed = end - start
    times.append(elapsed)

    print(f"Execution time: {elapsed:.6f}s")

    # Giai phong mang sau khi do
    del arr

plt.figure(figsize=(10, 6))

plt.plot(sizes, times, marker="o", label="O(n log n)")

plt.title("O(n log n) - Performance Benchmark")
plt.xlabel("Array size")
plt.ylabel("Execution time (seconds)")

plt.ticklabel_format(style="plain", axis="x")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
