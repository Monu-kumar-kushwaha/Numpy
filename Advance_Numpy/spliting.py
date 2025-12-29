"""
np.split() in equal parts

np.vsplit() vertical splitting
np.hsplit() horizontal splitting

"""

import numpy as np

# Splitting in equal parts
arr = np.array([10, 20, 30, 40, 50, 60])
print(arr)
new_arr = np.split(arr, 3)
print(new_arr)

# vertical splitting
arr_2d = np.array([[1,2,3], [4,5,6]])
print(arr_2d)
new_arr_2d = np.vsplit(arr_2d, 2)
print(new_arr_2d)

# horizontal splitting
arr_2d_h = np.array([[1,2,3], [4,5,6]])
print(arr_2d_h)
new_arr_2d_h = np.hsplit(arr_2d_h, 3)
print(new_arr_2d_h)