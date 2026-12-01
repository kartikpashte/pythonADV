import numpy as np

array = np.array(["A","B","C","D","E"])

x = array.view()
array[2] = "O"

print(array)
print(x)