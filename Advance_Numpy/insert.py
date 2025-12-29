"""

np.insert(array, index, value, axis=none)
array - original array
index - index when value to be inserted
value - value to be inserted
axis - axis along which to insert value. if none, array is flattened befor insertion
axis = 0 - insert along row wise
axis = 1 - insert along column wise


"""

import numpy as np
arr = np.array([10, 20, 30, 40, 50])
print(arr)
new_arr = np.insert(arr, 2, 25)  # inserting 25 at index 2
print(new_arr)