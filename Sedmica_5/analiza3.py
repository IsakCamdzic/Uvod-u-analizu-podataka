import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px


df = pd.read_csv("ufo_sightings.csv", low_memory=False)

df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

shape_count = df["shape"].value_counts().head(10)

shape_count.plot(kind="bar")

plt.title("Most common UFO Shapes")
plt.xlabel("Shape")
plt.ylabel("Count")

plt.show()