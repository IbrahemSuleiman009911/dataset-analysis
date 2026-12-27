import pandas as pd
import numpy as np

df = pd.read_csv("data/vgsales.csv")
print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())
#___________________________________________________________________________
# Year: only 271 of 16,598 rows (about 1.6%) are missing. A made-up year would be wrong,
df = df.dropna(subset=["Year"])
df["Year"] = df["Year"].astype(int)   

df["Publisher"] = df["Publisher"].fillna("Unknown")

print(df.isna().sum())
print(df.shape)
#___________________________________________________________________________
# loc selects by label: rows labeled 0 to 4 (the end is included) and the named columns
print(df.loc[0:4, ["Name", "Platform", "Global_Sales"]])

print(df.iloc[0:5, 0:3])

action_recent = df[(df["Genre"] == "Action") & (df["Year"] >= 2010)]
print(action_recent.shape)
print(action_recent.head())
#___________________________________________________________________________
# New column: North America's share of each game's global sales, in percent
df["NA_Share_Pct"] = df["NA_Sales"] / df["Global_Sales"] * 100

top5 = df.sort_values("Global_Sales", ascending=False).head(5)
print(top5[["Name", "Platform", "Global_Sales"]])

genre_stats = df.groupby("Genre")["Global_Sales"].agg(["mean", "count"])
print(genre_stats.sort_values("mean", ascending=False))
#___________________________________________________________________________
#  NumPy work   
sales = df["Global_Sales"].to_numpy()

print(sales.mean(), sales.std(), sales.max())

best = sales.argmax()
print(best, df.iloc[best]["Name"])   # iloc, not loc, because dropna left gaps in the labels

labels = np.where(sales > 1, "hit", "not hit")
print(labels[:10])

hits = sales[sales > 1]
print(len(hits))
#___________________________________________________________________________
# Normalize with broadcasting: subtract the mean and divide by the std for every value at once
normalized = (sales - sales.mean()) / sales.std()
print(normalized[:5], normalized.mean(), normalized.std())

print(df["Global_Sales"].std(), sales.std())[200~# Summary table: global sales statistics for each platform
import os
summary = df.groupby("Platform")["Global_Sales"].agg(["mean", "max", "count"])
os.makedirs("results", exist_ok=True)
summary.to_csv("results/summary.csv")
# z-score: how many standard deviations each game's NA sales are from the average
x = df["NA_Sales"].to_numpy()
df["NA_Sales_Z"] = (x - x.mean()) / x.std()
print(df["NA_Sales_Z"].head())
