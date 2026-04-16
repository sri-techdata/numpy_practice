import pandas as pd
import numpy as np
data = {"Name": ["A","B","C","D"],"Marks": [85,np.nan,90,70]}
df = pd.DataFrame(data)
print(df)
print(df.isnull())#show true or false
print(df.isnull().sum())#count missing values
df_clean = df.dropna()#remove missing rows
print(df_clean)
df["Marks"]  = df["Marks"].fillna(df["Marks"].mean())#fill missing vakues
print(df)
df.rename(columns={"Marks": "Score"}, inplace=True)
print(df)
df.drop_duplicates(inplace=True)#duplicates remove 

#task
df = pd.read_csv("bus_data.csv")
print(df)
print(df.isnull())
print(df.isnull().sum())
df["Passengers"]  = df["Passengers"].fillna(df["Passengers"].mean())
df.rename(columns={"Passengers": "Total_Passangers"})
df.drop_duplicates()

