# Zero - dimensional

import numpy as np
zeros_array = np.zeros(3)
print(zeros_array)

# One - dimensional Array

import numpy as np
arr = np.array(43)
print(arr)

#or
import numpy as np
ones_array = np.ones((3,3))
print(ones_array)

# Two - dimensional Array 

import numpy as np 
arr = np.array([[1,2,3], [4,5,6]])
print(arr)

# Three - dimensional Array

import numpy as np
arr = np.array([[[1,2,3], [4,5,6]], [[7,8,9],[10,11,12]]])
print(arr)

# Full shape (values)

import numpy as np
filled_array = np.full((2,3), 3)
print(filled_array)

# Sequence number

import numpy as np
arr = np.arange(1,10,2)
print("Arange Squence number : ", arr)

# Identity Matrix

import numpy as np
identity_matrix = np.eye(3)
print("Identity matrics : ", identity_matrix)

# Check number of dimensions

import numpy as np

a = np.array(34)
b = np.array([1,2,3,4,5])
c = np.array([[1,2,3], [4,5,6]])
d = np.array([[[1,2,3], [4,5,6]],[[7,8,9], [10,11,12]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

