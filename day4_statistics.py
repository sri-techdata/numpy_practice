#Random Number
import numpy as np
print(np.random.rand(5)) # [0 1) flot/Decimals  never reach one
print(np.random.randint(1,50,5))# low high size  Int/Whole no  never reach 50
#Statistics Function
arr = np.array([10,20,30,40,50])
print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))
print(np.min(arr))
print(np.max(arr))
#2D 
data = np.array([[10,20,30],[40,50,60]])
print(np.mean(data))
print(np.max(data))

#Task
df = np.random.rand(10)
print(df)
print("Mean:",np.mean(df))
print("Max:",np.max(df))
print("Min:",np.min(df))
matrix = np.array([[1,2,3],[4,5,6]])
print(np.mean(matrix))


#Mini project
marks = np.array([35,80,95,78,92,88])
print("Averages:",np.mean(marks))
print("Highest:",np.max(marks))
print("Lowest:",np.min(marks))