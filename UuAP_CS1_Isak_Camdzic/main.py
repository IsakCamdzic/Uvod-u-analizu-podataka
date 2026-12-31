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





# HIPOTEZA 1 (Fokus - Sezonalnost po mjesecima):
# "U Sjevernoj Karolini se tokom ljeta i jeseni (od juna do novembra) biljezi
# znatno veci broj prijava vidjenja NLO-a nego tokom zime i proljeca (od decembra do maja)."
print("\n--- HIPOTEZA 1: Prijave po mjesecima i godisnjim dobima ---")

prijave_po_mjesecima = df_nc_radni["month"].value_counts().sort_index()
nazivi_mjeseci = ["Jan", "Feb", "Mar", "Apr", "Maj", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dec"]
prosjek_mjesec = np.mean(prijave_po_mjesecima.values)

for m, broj in prijave_po_mjesecima.items():
    print(f"  {nazivi_mjeseci[m - 1]}: {broj}")

# Podjela po godisnjim dobima
zima = df_nc_radni["month"].isin([12, 1, 2]).sum()
proljece = df_nc_radni["month"].isin([3, 4, 5]).sum()
ljeto = df_nc_radni["month"].isin([6, 7, 8]).sum()
jesen = df_nc_radni["month"].isin([9, 10, 11]).sum()

ljeto_i_jesen = ljeto + jesen
zima_i_proljece = zima + proljece
udio_ljeto_jesen = (ljeto_i_jesen / len(df_nc_radni)) * 100

print(f"Prosjek prijava po mjesecu: {prosjek_mjesec:.2f}")
print(f"Zima: {zima}, Proljece: {proljece}, Ljeto: {ljeto}, Jesen: {jesen}")
print(f"Ljeto + Jesen ukupno: {ljeto_i_jesen} ({udio_ljeto_jesen:.1f}%)")
print(f"Zima + Proljece ukupno: {zima_i_proljece} ({100 - udio_ljeto_jesen:.1f}%)")

# Grafik 1: Broj prijava po mjesecima
plt.figure(figsize=(9, 5))
plt.bar(nazivi_mjeseci, prijave_po_mjesecima.values, color="steelblue", edgecolor="black")
plt.axhline(prosjek_mjesec, color="crimson", linestyle="--", label=f"Prosjek ({prosjek_mjesec:.1f})")
plt.title("Broj prijava vidjenja NLO-a po mjesecima u Sjevernoj Karolini (2000-2013)")
plt.xlabel("Mjesec")
plt.ylabel("Broj prijava")
plt.legend()
plt.tight_layout()
plt.savefig("grafik_1_prijave_po_mjesecima.png", dpi=150)
plt.close()

# Grafik 2: Broj prijava po godisnjim dobima
godisnja_doba = ["Zima\n(Dec-Feb)", "Proljece\n(Mar-Maj)", "Ljeto\n(Jun-Aug)", "Jesen\n(Sep-Nov)"]
vrijednosti_doba = [zima, proljece, ljeto, jesen]

plt.figure(figsize=(8, 5))
plt.bar(godisnja_doba, vrijednosti_doba, color=["lightskyblue", "mediumseagreen", "gold", "darkorange"], edgecolor="black")
plt.title("Broj prijava vidjenja NLO-a po godisnjim dobima u Sjevernoj Karolini (2000-2013)")
plt.xlabel("Godisnje doba")
plt.ylabel("Broj prijava")
plt.tight_layout()
plt.savefig("grafik_2_prijave_po_godisnjim_dobima.png", dpi=150)
plt.close()

