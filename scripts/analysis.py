import pandas as pd

df = pd.read_csv("../data/cleaned/superstore_cleaned.csv")

print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())

print(df.groupby("Category")["Profit"].sum())
