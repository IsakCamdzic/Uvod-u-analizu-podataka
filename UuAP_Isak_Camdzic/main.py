import pandas as pd 
from datetime import datetime

df = pd.read_csv("ufo_sightings.csv")
print(df.shape)

# Samo North Carolina
df_nc = df.loc[df["state"] == "nc"]

# Razlika u redovima 868556 (df_nc ima 2019 redova)
print(df_nc.shape)

df_nc["datetime"] = pd.to_datetime(df_nc["datetime"], format="mixed", dayfirst=True, errors="coerce")


# 615 redova razlike (df_nc ima 1404)
df_nc_working = df_nc.loc[df_nc["datetime"].between("2000-01-01", "2012-12-31")]

