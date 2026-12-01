import numpy as np

array = np.array(["A","B","C","D","E"])

x = array.copy()
array[1] = "Z"

print(array)
print(x)