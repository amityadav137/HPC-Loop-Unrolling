
import numpy as np
import time

# Generate test data
data = np.random.randint(0, 100, size=1000000)

# Baseline function
def normal_loop(arr):
    result = np.empty_like(arr)
    for i in range(len(arr)):
        result[i] = arr[i] * 2
    return result

# Optimized function using loop unrolling
def loop_unrolled(arr):
    result = np.empty_like(arr)
    n = len(arr)
    i = 0
    while i <= n - 4:
        result[i] = arr[i] * 2
        result[i+1] = arr[i+1] * 2
        result[i+2] = arr[i+2] * 2
        result[i+3] = arr[i+3] * 2
        i += 4
    while i < n:
        result[i] = arr[i] * 2
        i += 1
    return result

# Performance Test
start_normal = time.perf_counter()
normal_loop(data)
end_normal = time.perf_counter()

start_unrolled = time.perf_counter()
loop_unrolled(data)
end_unrolled = time.perf_counter()

normal_time = end_normal - start_normal
unrolled_time = end_unrolled - start_unrolled

print(f"Normal Loop Time: {normal_time:.6f} seconds")
print(f"Unrolled Loop Time: {unrolled_time:.6f} seconds")
