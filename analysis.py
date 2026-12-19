import pandas as pd

df = pd.read_csv("data/vgsales.csv")
print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())