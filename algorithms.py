
# Bai 1 - O(1)
def get_first(arr):
    return arr[0]


# Bai 2 - O(n)
def print_all(arr):
    for item in arr:
        pass


# Bai 3 - O(n^2)
def print_pairs(arr):
    for i in arr:
        for j in arr:
            pass


# Bai 4 - O(log n)
def calculate(arr):
    n = len(arr)

    while n > 1:
        n //= 2


# Bai 5 - O(n)
def calculate_5(arr):
    for x in arr:
        pass

    for y in arr:
        pass


# Bai 6 - O(n log n)
def linearithmic(arr):
    n = len(arr)

    for item in arr:
        j = n

        while j > 1:
            j //= 2


# Bai 7 - O(2^n)
def exponential(arr):
    def recursive(index):
        if index == len(arr):
            return

        recursive(index + 1)
        recursive(index + 1)

    recursive(0)


# Bai 8 - O(n!)
def factorial_work(arr):
    def recursive(n):
        if n == 0:
            return

        for i in range(n):
            recursive(n - 1)

    recursive(len(arr))
