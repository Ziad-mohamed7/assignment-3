import numpy as np

arr = np.random.randint(1, 101, (3, 3))
print("Original:")
print(arr)

normalized = (arr - arr.min()) / (arr.max() - arr.min())
print("Normalized:")
print(normalized)
