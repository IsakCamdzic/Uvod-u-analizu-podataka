import csv
import json

def uklanjanje_duplikata(fajl):
        
    vidjeno = set()
    jedinstveni = []
    duplikati = []

    with fajl.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            kljuc = r["narudzba_id"]
            if kljuc in vidjeno:
                duplikati.append({
                    "narudzba_id": kljuc,
                    "datum": r.get("datum"),
                    "poruka": f"Duplikat {kljuc}"
                })
                continue
            vidjeno.add(kljuc)
            jedinstveni.append(r)
    
    return jedinstveni, duplikati
