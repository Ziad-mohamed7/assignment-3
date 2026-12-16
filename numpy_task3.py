import numpy as np

arr = np.random.randint(1, 100, (5, 5))
print(arr)

sorted_arr = np.sort(arr, axis=0)
second_largest = sorted_arr[-2]

print("Second largest in each column:", second_largest)
