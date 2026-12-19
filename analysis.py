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

print(df.loc[0:4, ["Name", "Platform", "Global_Sales"]])

print(df.iloc[0:5, 0:3])

action_recent = df[(df["Genre"] == "Action") & (df["Year"] >= 2010)]
print(action_recent.shape)
print(action_recent.head())