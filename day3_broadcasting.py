#Broadcasting
import numpy as np
arr = np.array([10,20,30])
print(arr + 5)
#Array + Array
a = np.array([[1,2,3],[4,5,6]])
b = np.array([10,20,30])
print(a + b)
#Multiply
print(a * 2)
print(b * 15)
#Create zeores & Ones
print(np.zeros((2,3)))   
print(np.ones((2,3)))   
#Range
print(np.arange(1,10))     # Creating Sequences
#Reshape
arr = np.arange(6)  # Reshaping Arrays
print(arr.reshape(2, 3))

#Task
arr = np.array([1,2,3])
print(arr)
print (arr + 10)
a = np.array([[11,12,13],[14,15,16]])
print(a + 5)
arr = np.arange(6)
print(arr.reshape(3,2))