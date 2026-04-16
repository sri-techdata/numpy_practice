import pandas as pd
df = pd.read_csv("data.csv")
print(df)
print(df.head())
print(df.tail())
print(df.info()) #show columns ,data type ,missing values
print(df.describe())#show statistic

#Task
df = pd.read_csv("students.csv")
print(df)
print(df.head(10))
print(df.info())
print(df.describe())


