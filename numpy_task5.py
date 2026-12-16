import numpy as np

arr = np.random.randint(1, 51, 30)
print("Before:", arr)

arr[(arr % 3 == 0) | (arr % 5 == 0)] = -1

print("After:", arr)
