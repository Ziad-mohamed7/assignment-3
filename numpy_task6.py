import numpy as np

arr = np.random.randint(0, 100, (3, 3))
print("Original:")
print(arr)

means = arr.mean(axis=1, keepdims=True)
result = arr - means

print("After subtracting row means:")
print(result)
