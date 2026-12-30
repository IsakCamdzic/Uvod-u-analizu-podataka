import pandas as pd 

df = pd.read_csv("account_profiles.csv")
edges = pd.read_csv("network_edges.csv")

print(df.shape)
print(df.columns)

print(df.info)

print(edges.shape)
print(edges.head())
print(edges.isnull().sum())

edges_rings = edges.dropna(subset=["ring_id"])
print(edges_rings.shape)

print(edges_rings["ring_id"].nunique())
print(edges_rings["ring_id"].value_counts().head(5))