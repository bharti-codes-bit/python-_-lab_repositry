import numpy as np

n = int(input().strip())
arr = np.array(list(map(int, input().strip().split())), dtype=float)

# Ensure we have n elements
arr = arr[:n]

max_val = np.max(arr)
min_val = np.min(arr)
mean_val = np.mean(arr)

# Elements at indices 1, 3, 5, ... using slicing
odd_index_elements = arr[1::2]

# Add 5 to every element using a vectorized operation
plus_five = arr + 5

print(f"Max: {max_val:g}")
print(f"Min: {min_val:g}")
print(f"Mean: {mean_val:.2f}")
print("Elements at odd indices (1, 3, 5, ...):", odd_index_elements)
print("Array after adding 5:", plus_five)
