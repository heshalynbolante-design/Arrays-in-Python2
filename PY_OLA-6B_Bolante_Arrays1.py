import numpy as np

print("Numpy arrays")
while True:
    try:
        elements = int(input("Enter number of elements higher than or equal to 4: "))
        a = np.zeros(elements, dtype=int)
        for i in range(len(a)):
            while True:
                try:
                    x = int(input(f"Enter element {i + 1}: "))
                    a[i] = x
                    break
                except ValueError:
                    print("Invalid input, Try again")
        break
    except IndexError:
        print("Invalid input, Try again")

print(a[0])
print(a[2] + a[3])