# import numpy as np

# arr = np.array([1,2,3,4,5,6,7,8,9,10])

# fillter_arr = []

# for element in arr:
#     if element > 6:
#         fillter_arr.append(1)
#     elif element < 6:
#         fillter_arr.append(2)
#     else:
#         fillter_arr.append(0)

# newarr = arr[fillter_arr]
# print(fillter_arr)



import numpy as np

arr = np.array([56,76,5,43,2,86,6])

fillter_arr = []

for element in arr:
    if element % 2 == 0:
        fillter_arr.append(0)
    else:
        fillter_arr.append(1)

newarr = arr[fillter_arr]
print(fillter_arr)