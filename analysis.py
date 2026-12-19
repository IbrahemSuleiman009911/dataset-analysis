import pandas as pd

df = pd.read_csv("data/vgsales.csv")
print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())

df = df.dropna(subset=["Year"])
df["Year"] = df["Year"].astype(int)   

df["Publisher"] = df["Publisher"].fillna("Unknown")

print(df.isna().sum())
print(df.shape)