import numpy as np

arr = np.array([1,2,3,4,2,5,6,7,2])

# x = np.where(arr==2)
# x = np.where(arr%2==0)
x = np.where(arr%2==1)

print(x)