import numpy as np

arr1 = np.array([[1,2,3],[10,20,30]])
arr2 = np.array([[4,5,6],[40,50,60]])

arr3 = np.concatenate((arr1,arr2),axis = 1)

print(arr3)