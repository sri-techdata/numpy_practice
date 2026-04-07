#Indexing
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[0])  # first element
print(arr[2])  # third element
#Slicing
print(arr[1:4]) # index 1 to 3
#Step slicing
print(arr[::1])  # Skip element
#2D array indexing
matrix = np.array([[1,2,3],[4,5,6]])
print(matrix[0,1]) # row 0, column 1

#Task
arr = np.array([5,10,15,20,25,30])
print(arr[2])
print(arr[:4])
print(arr[::2])
matrix = np.array([[11,12,13],[14,15,16]])
print(matrix[1,0])
