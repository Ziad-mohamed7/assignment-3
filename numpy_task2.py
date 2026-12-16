import numpy as np

arr = np.random.randint(1, 101, 10)
print("Array:", arr)

x = int(input("Enter X: "))

diff = np.abs(arr - x)
index = diff.argmin()

print("Closest value:", arr[index])
