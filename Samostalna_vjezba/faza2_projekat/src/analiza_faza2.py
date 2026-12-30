import numpy as np

prodavnice = np.array([
    "Tuzla_Centar", "Sarajevo_SCC", "Mostar_Mepas",
    "BanjaLuka_Delta", "Zenica_Grad", "Bihac_Una"
])
dani = np.array(["Pon", "Uto", "Sri", "Cet", "Pet"])

# Matrica (6 prodavnica x 5 radnih dana) - dnevni promet u KM
sirovi_promet = np.array([
    [1200.0,  1350.0,   -50.0,  1400.0,  1850.0],  # Tuzla_Centar
    [2100.0,  np.nan,  2250.0,  2400.0,  3100.0],  # Sarajevo_SCC
    [ 850.0,   900.0,   920.0,  -120.0,  1150.0],  # Mostar_Mepas
    [1600.0,  1550.0,  1700.0,  1650.0,  2200.0],  # BanjaLuka_Delta
    [ 600.0,   580.0,  np.nan,   620.0,   750.0],  # Zenica_Grad
    [ 950.0,  1020.0,   980.0,  1100.0, 15000.0],  # Bihac_Una (15000 = greška kase!)
], dtype=np.float64)

clean = sirovi_promet.copy()

maska = (clean < 0) | (clean > 5000)

print(f"Broj nemogucih vrijednosti: {maska.sum()}")


cist_promet = np.where(maska, np.nan, sirovi_promet)

medijan = np.nanmedian(cist_promet, axis=1, keepdims=True)

popunjeno = np.where(np.isnan(cist_promet), medijan, cist_promet)


sedmicni_promet = np.sum(popunjeno, axis=1, keepdims=True)


ukupan_promet = np.sum(sedmicni_promet, axis=0, keepdims=1)
print(f"Ukupan sedmicni promet: {ukupan_promet[0][0]} KM.")

prosjek = np.mean(popunjeno, axis=0, keepdims=True)
dnevni_prosjek = np.round(prosjek, 2)

print(f"Dnevni prosjek: {dnevni_prosjek}")

najbolja_prodavnica = np.argmax(sedmicni_promet)
print(prodavnice[najbolja_prodavnica])

dnevni_promet = np.sum(popunjeno, axis=0)
idx_najjaceg_dana = np.argmax(dnevni_promet)

print(dani[idx_najjaceg_dana])

odstupanje_od_dana = popunjeno - dnevni_prosjek
print(odstupanje_od_dana)

print(np.min(odstupanje_od_dana))
print(np.max(odstupanje_od_dana))