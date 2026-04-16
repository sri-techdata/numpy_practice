import pandas as pd
df = pd.read_csv("sales.csv")
print(df)
print(df["Sales"].sum())
print(df["Sales"].mean())
top_product = df.loc[df["Sales"].idxmax()]
print(top_product)
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)
sorted_df = df.sort_values(by="Sales", ascending=False)
print(sorted_df)
filtered = df[df["Sales"] > 10000]
print(filtered)
df["Revenue"] = df["Sales"] * df["Quantity"]
print(df)
category_revenue = df.groupby("Category")["Revenue"].sum()
print(category_revenue)
print("\nFinal Summary:")
print(df["Revenue"].sum())
print(df.loc[df["Revenue"].idxmax()])