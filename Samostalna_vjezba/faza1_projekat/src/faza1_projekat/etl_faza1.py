from pathlib import Path
import csv
import re
from datetime import datetime
from duplikati import uklanjanje_duplikata
from parser_datuma import parser_datuma

# /home/isak/Documents/Fakultet/Uvod u analizu podataka/Samostalna_vjezba/faza1_projekat
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

RAW_DIR = ROOT_DIR / "data" / "raw"

ulaz = RAW_DIR / "prodaja_prljavo.csv"

# Set jedinstevnih podataka, jedinstven narudzba_id
set_jedinstevnih = uklanjanje_duplikata(ulaz)

for s in set_jedinstevnih:
    datumi = []
    novi_datum = parser_datuma(s["datum"])
    if novi_datum is None: 
        print("Neispravan format ili datum.")
        continue
    print(novi_datum)

