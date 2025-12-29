"""
reshape(row, column) specific new shape
if dimension same
"""

import numpy as np
arr = np.array([1,2,3,4,5,6])
Reshaped_arr = arr.reshape(2,3)
print(Reshaped_arr)   # Reshape in 1d to 2d with 2 row and 3 column 