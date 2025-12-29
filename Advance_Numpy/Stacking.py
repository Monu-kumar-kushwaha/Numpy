"""
np.stacking
vstack() row wise stacking
hstack() column wise staacking
"""

import numpy as np

arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

print(np.vstack((arr1, arr2)))  # Arranging as rows wise
print(np.hstack((arr1, arr2)))   # Arrangiing as column wise

