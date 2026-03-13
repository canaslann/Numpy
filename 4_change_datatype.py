import numpy as np

array = np.array([1,2,3,4,5,6])

print(array.dtype)

array = array.astype("float64")
print(array.dtype)
print(array)