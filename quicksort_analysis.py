import random
import time
import sys

# Increase recursion limit safely for large arrays
sys.setrecursionlimit(3000)

# ----------------------------
# Deterministic Quicksort
# ----------------------------
def deterministic_partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def deterministic_quicksort(arr, low, high):
    if low < high:
        p = deterministic_partition(arr, low, high)
        deterministic_quicksort(arr, low, p - 1)
        deterministic_quicksort(arr, p + 1, high)

# ----------------------------
# Randomized Quicksort
# ----------------------------
def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    return deterministic_partition(arr, low, high)

def randomized_quicksort(arr, low, high):
    if low < high:
        p = randomized_partition(arr, low, high)
        randomized_quicksort(arr, low, p - 1)
        randomized_quicksort(arr, p + 1, high)

# ----------------------------
# Benchmarking
# ----------------------------
def measure_time(func, arr):
    start = time.perf_counter()
    func(arr, 0, len(arr) - 1)
    end = time.perf_counter()
    return end - start

def benchmark():
    sizes = [100, 500, 1000, 5000]
    distributions = ['random', 'sorted', 'reverse', 'duplicates']

    for n in sizes:
        for dist in distributions:
            if dist == 'random':
                arr = [random.randint(0, n) for _ in range(n)]
            elif dist == 'sorted':
                arr = list(range(n))
            elif dist == 'reverse':
                arr = list(range(n, 0, -1))
            elif dist == 'duplicates':
                arr = [random.randint(0, 10) for _ in range(n)]
            
            arr1 = arr.copy()
            arr2 = arr.copy()

            t_det = measure_time(deterministic_quicksort, arr1)
            t_rand = measure_time(randomized_quicksort, arr2)

            print(f"Size {n} - {dist} case: Deterministic={t_det:.5f}s, Randomized={t_rand:.5f}s")

if __name__ == "__main__":
    print("Running Quicksort Performance Tests...")
    benchmark()
