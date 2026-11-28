import numpy as np

data = np.array([[
    ["a","b","c"],
    ["d","e","f"],
    ["g","h","i"]
]])

# print(data[2] + data[2])

# print(data[1,2] + data[0,1])

print(data[0,1,1] + data[0,1,0])