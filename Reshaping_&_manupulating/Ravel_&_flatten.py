"""
ravel --> view from multidimensional to 1d array
flatten --> copy from multidimentional to 1d array
"""
import numpy as np

arr_2d = np.array([[1,2,3], [4,5,6]])
print(arr_2d.ravel())  # view of original array as 1d array
print(arr_2d.flatten())  # copy of original array as 1d array