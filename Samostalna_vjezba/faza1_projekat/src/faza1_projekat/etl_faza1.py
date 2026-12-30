from pathlib import Path
import csv
import re
import json
from datetime import datetime
from duplikati import uklanjanje_duplikata
from parser_datuma import parser_datuma
from iznos import standardizacija_iznosa
from grad import standardizacija_naziva_grada
from kupac import standardizacija_kupac_id

# /home/isak/Documents/Fakultet/Uvod u analizu podataka/Samostalna_vjezba/faza1_projekat
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

RAW_DIR = ROOT_DIR / "data" / "raw"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"

ulaz = RAW_DIR / "prodaja_prljavo.csv"
izlaz = PROCESSED_DIR / "clean_sales.csv"
pogresni_redovi = PROCESSED_DIR / "rejected.json"
izvjestaj = PROCESSED_DIR / "report.json"



# Lista jedinstevnih podataka, jedinstven narudzba_id
jedinstevni, duplikati = uklanjanje_duplikata(ulaz)

ocisceni = []
odbijeni = list(duplikati)


for s in jedinstevni:
    novi_datum = parser_datuma(s["datum"])
    novi_iznos = standardizacija_iznosa(s["iznos"])
    novi_grad = standardizacija_naziva_grada(s["grad"])
    kupac_id = standardizacija_kupac_id(s["napomena"])

    if novi_datum is None:
        odbijeni.append({
            "narudzba_id": s["narudzba_id"],
            "datum": s["datum"],
            "poruka": "Neispravan format ili datum",
        })
        continue
    
    if novi_iznos is None or novi_iznos < 0:
        odbijeni.append({
            "narudzba_id": s["narudzba_id"],
            "datum": s["datum"],
            "poruka": "Neispravan iznos ili negativan",
        })
        continue

    novi_red = {
        "narudzba_id": s["narudzba_id"],
        "datum": novi_datum.isoformat(),
        "grad": novi_grad,
        "kategorija": s["kategorija"],
        "iznos": novi_iznos,
        "kupac_id": kupac_id
    }
    ocisceni.append(novi_red)

with pogresni_redovi.open("w", encoding="utf-8") as f:
    json.dump(odbijeni, f, ensure_ascii=False, indent=2)

if ocisceni:
    polja = list(ocisceni[0].keys())
    with izlaz.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=polja)
        writer.writeheader()
        writer.writerows(ocisceni)




# izvjestaj_list = [
#     {
        
#     }
# ]
# # with izvjestaj.open("w", encoding="utf-8") as f:
    