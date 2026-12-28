import numpy as np

print("Numpy arrays")
while True:
    try:
        elements = int(input("Enter number of elements: "))
        a = np.zeros(elements, dtype=int)
        for i in range(len(a)):
            while True:
                try:
                    x = int(input(f"Enter element {i + 1}: "))
                    a[i] = x
                    break
                except ValueError:
                    print("Invalid input, Try again")

        print("Resulting Array:", a)
        print("Type of 'a':", type(a),"\n")
        break
    except ValueError:
        print("Invalid input, Try again")

#Dimensions in array
a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]],
[[1, 2, 3], [4, 5, 6]]])
print("Dimensions in array ")
print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

#Higher Dimensional Arrays
arr = np.array([1, 2, 3, 4], ndmin=5)
print(arr)
print('Number of dimensions :',
 arr.ndim)

