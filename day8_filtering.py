import pandas as pd
data = { "Name": ["A","B","C","D","E"],"Marks":[85,80,90,70,95]}
df = pd.DataFrame(data)
print(df)
print(df[df["Marks"]>80])#Filtering
print(df[(df["Marks"]>80)&(df["Marks"]<95)])#multiple condition
print(df[df["Marks"]>80]["Name"])
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >75 else "Fail")#new consition
print(df)

#Task
df = pd.read_csv("students.csv")
print(df)
print(df[df["Total"]>250])
print(df[(df["Physics"]>80)&(df["Physics"]<90)])
print(df[df["Total"]>250]["Department"])
