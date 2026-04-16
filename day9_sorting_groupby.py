import pandas as pd
data = { "Name": ["A","B","C","D","E"],"Marks": [85,610,90,70,95],
        "Dept": ["CS","IT","CS","IT","CS"]}
df = pd.DataFrame(data)
print(df)
print(df.sort_values(by="Marks"))#ascending
print(df.sort_values(by="Marks",ascending=False))#descending
print(df.groupby("Dept")["Marks"].mean())
print(df.groupby("Dept")["Name"].count)
print(df.groupby("Dept")["Marks"].agg(['mean',"max","min"]))

#Task
df = pd.read_csv("students.csv")
sorted_df = df.sort_values(by="Chemistry",ascending=False)
print(sorted_df)
grouped = df.groupby("Department")["Chemistry"].agg(["max","count"])
print(grouped)
