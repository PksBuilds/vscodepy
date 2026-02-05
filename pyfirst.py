import numpy as np

# Create 1D array
arr = np.array([1, 2, 3, 4, 5, 6])

# Reshape to 2 rows, 3 columns
matrix = arr.reshape(2, 3)

print("Original:", arr)
print("Reshaped (2x3):\n", matrix)