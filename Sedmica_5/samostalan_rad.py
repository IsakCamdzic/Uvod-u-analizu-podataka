import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ufo_sightings.csv", low_memory=False)

df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

df["year"] = df["datetime"].dt.year
df["month"] = df["datetime"].dt.month
df["hour"] = df["datetime"].dt.hour

df = df.dropna(subset=["year", "month", "hour"])

year_counts = df["year"].value_counts().sort_index()
country_counts = df["country"].value_counts().sort_index()
shape_counts = df["shape"].value_counts().head(10)

year_counts.plot()
plt.figure()
year_counts.plot()
plt.title("UFO Sightings per Year")
plt.xlabel("Year")
plt.ylabel("Number of Sightings")
plt.show()

country_counts.plot(kind="bar")
plt.show()

shape_counts.plot(kind="bar")
plt.show()


