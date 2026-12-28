import numpy as np

r1 = int(input("Enter Rows for array 1: "))
c1 = int(input("Enter Columns for array 1: "))
m1 = []
for i in range(r1):
    l1 = []
    for j in range(c1):
        v1 = int(input())
        l1.append(v1)
    m1.append(l1)


r2 = int(input("Enter Rows for array 2: "))
c2 = int(input("Enter Columns for array 2: "))  #=
m2 = []
for i in range(r2):
    l2 = []
    for j in range(c2):
        v2 = int(input())
        l2.append(v2)
    m2.append(l2)

arr = np.concatenate((m1, m2), axis=1)
print(arr)
