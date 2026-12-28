import numpy as np
print("Accessing 2D array")
arr = np.array([[1,2,3,4,5],
 [6,7,8,9,10]])
print('2nd element on 1st row: ',
 arr[0, 1])

print("Accessing 3D array")
arr = np.array([[[1, 2, 3], [4, 5, 6]],
[[7, 8, 9], [10, 11, 12]]])
print("Accessed arrays ",arr[0, 1, 2])

print("Negative Indexing")
arr = np.array([[1,2,3,4,5],
 [6,7,8,9,10]])
print('Last element from 2nd dim:', arr[1, -1])

print("Slicing arrays")
arr1= np.array([1, 2, 3, 4, 5, 6, 7])
print(arr1[1:5])
arr2 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr2[4:])
arr3 = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr3[:4],"\n")

print("Checking Data Types")
arr4 = np.array([1, 2, 3, 4])
print(arr4.dtype)
arr5 = np.array(['apple', 'banana',
 'cherry'])
print(arr5.dtype,"\n")

print("Defined Data Type")
arr6 = np.array([1, 2, 3, 4], dtype='S')
print(arr6)
print(arr6.dtype)
arr7 = np.array([1, 2, 3, 4], dtype='i4')
print(arr7)
print(arr7.dtype,"\n")

print("Numpy copy")
arr = np.array([1, 2, 3, 4, 5])
x = arr.copy()
arr[0] = 42
print(arr)
print(x,"\n")

print("Numpy view")
arr = np.array([1, 2, 3, 4, 5])
x = arr.view()
arr[0] = 42
print(arr)
print(x)

print("Numpy array shape")
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(arr.shape,"\n")

print("Reshape from 1D to 2D")
arr = np.array([1, 2, 3, 4, 5, 6, 7,
 8, 9, 10, 11, 12])
newarr = arr.reshape(4, 3)
print(newarr,"\n")

print("Reshape from 1D to 3D")
arr = np.array([1, 2, 3, 4, 5, 6, 7,
 8, 9, 10, 11, 12])
newarr = arr.reshape(2, 3, 2)
print(newarr,"\n")

