import numpy as np

arr = np.array([1,2,3,4,5])

x = arr.view()

arr[0] = 55
print(arr)
print(x)
