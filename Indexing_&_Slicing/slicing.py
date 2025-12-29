"""
slicing

array[Start:Stop:Step]

array[Start:end] - Start to end -1

negative Step - reverse order


"""

import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])
print(arr[1:4]) # accessing element from index 1 to 3
print(arr[:4]) # accessing element from start to index 3
print(arr[2:]) # accessing element from index 2 to end
print(arr[::2])  # accessing element with step 2
print(arr[::-1]) # accessing element in reverse order