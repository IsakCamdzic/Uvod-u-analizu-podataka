import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# Ucitavanje pocetne tabele
df = pd.read_csv("ufo_sightings.csv", low_memory=False)
print("1. Ukupno redova nakon ucitavanja:", len(df))

# Izdvajanje samo kolona koje nam trebaju za analizu
potrebne_kolone = ["datetime", "city", "state", "country"]
df = df[potrebne_kolone]
print("2. Broj redova nakon izdvajanja kolona:", len(df))

# Zadrzavanje samo prijava iz SAD-a (country == 'us')
df_us = df[df["country"] == "us"]
print("3. Broj redova samo za SAD (us):", len(df_us))

# Zadrzavanje samo prijava iz savezne drzave North Carolina (state == 'nc')
df_nc = df_us[df_us["state"] == "nc"].copy()
print("4. Broj redova za North Carolina (nc):", len(df_nc))

# Ciscenje kolone datetime (americki format MM/DD/YYYY HH:MM)
# Neispravni zapisi (npr. sat '24:00' ili obicni brojevi iz Excela bez sata) postaju NaT
df_nc["datetime"] = pd.to_datetime(df_nc["datetime"], errors="coerce")
broj_neispravnih = df_nc["datetime"].isna().sum()
print("   Broj neispravnih datuma koji se brisu:", broj_neispravnih)

# Brisanje redova sa neispravnim datumom
df_nc = df_nc.dropna(subset=["datetime"])
print("5. Broj redova nakon ciscenja datuma:", len(df_nc))

# Pravljenje novih vremenskih kolona
df_nc["year"] = df_nc["datetime"].dt.year
df_nc["month"] = df_nc["datetime"].dt.month
df_nc["hour"] = df_nc["datetime"].dt.hour
df_nc["day_of_week"] = df_nc["datetime"].dt.day_of_week  # 0 = Ponedjeljak, 6 = Nedjelja

# Ogranicavanje na period od 2000. do 2013. godine (ukljucujuci obje godine)
df_nc_radni = df_nc[(df_nc["year"] >= 2000) & (df_nc["year"] <= 2013)].copy()
print("6. Konacan broj redova za period 2000-2013:", len(df_nc_radni))


