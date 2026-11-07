import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px


df = pd.read_csv("ufo_sightings.csv", low_memory=False)

df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

df["year"] = df["datetime"].dt.year
df["month"] = df["datetime"].dt.month
df["hour"] = df["datetime"].dt.hour

year_counts = df["year"].value_counts().sort_index()

plt.figure()
year_counts.plot()
plt.title("UFO Sightings per Year")
plt.xlabel("Year")
plt.ylabel("Number of Sightings")
plt.show()

fig = px.scatter_geo(
    df,
    lat="latitude",
    lon="longitude",
    hover_name="city",
    color="country",
    title="Global UFO Sightings"
)

fig.show()