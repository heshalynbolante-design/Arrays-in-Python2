import numpy as np


def get_integer_array_from_user(length):
    noOfElements = []
    for _ in range(length):
        while True:
            try:
                user_input = input("Please enter an integer: ")
                integer_value = int(user_input)
                noOfElements.append(integer_value)
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer.")
    return noOfElements



arr1_length = 3
arr2_length = 3
print("Enter values for list arr1:")
arr1 = get_integer_array_from_user(arr1_length)

print("Enter values for list arr2:")
arr2 = get_integer_array_from_user(arr2_length)

array1=np.concatenate((arr1,arr2))
print("Concatinated ", array1)

