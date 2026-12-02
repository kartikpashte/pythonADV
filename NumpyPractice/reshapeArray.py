import numpy as np

data = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

newarray = data.reshape(2,3,2)

print(newarray)
print(newarray.shape)