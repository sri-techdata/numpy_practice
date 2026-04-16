import pandas as pd
#Create DatFrame
data={"Name":["A","B","C","D","E","G"],"Marks":[85,90,78,95,82,75]}
df = pd.DataFrame(data)
print(df)
print(df.head())#Show first 5 rows
print(df.tail())#Show last 5 rows
#Column access
print(df["Marks"])

#Task
data = {"Name":["Arju","Maya","Sri","Preetha","Adhi","Riya"],"Age":[18,20,19,21,17,20],
"Mark":[80,72,94,83,75,90]}
df = pd.DataFrame(data)
print(df)
print(df["Age"])