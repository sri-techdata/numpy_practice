import pandas as pd
df1 = pd.DataFrame({ "ID": [1, 2, 3],"Name": ["A", "B", "C"]})
df2 = pd.DataFrame({"ID": [1, 2, 3],"Marks": [85, 90, 78]})
result = pd.merge(df1, df2, on="ID")
print(result)
print(pd.merge(df1, df2, on="ID", how="left"))
print(pd.merge(df1, df2, on="ID", how="right"))
print(pd.merge(df1, df2, on="ID", how="outer"))
import pandas as pd
#Task
df1 = pd.read_csv("data.csv")
df2 = pd.read_csv("data1.csv")  
print(pd.merge(df1, df2, on="Name", how="inner"))
print(pd.merge(df1, df2, on="Name", how="outer"))
print(pd.merge(df1, df2, on="Name", how="left"))#all row df1
print(pd.merge(df1, df2, on="Name", how="right"))#all row df2

