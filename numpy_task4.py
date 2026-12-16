import numpy as np

arr = np.random.randint(1, 100, (6, 4))
print(arr)

sums = arr.sum(axis=1)
print("Row sums:", sums)

print("Rows with even sum:")
for i in range(6):
    if sums[i] % 2 == 0:
        print(i)
