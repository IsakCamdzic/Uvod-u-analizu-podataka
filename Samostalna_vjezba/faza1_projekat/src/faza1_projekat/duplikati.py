import csv

def uklanjanje_duplikata(fajl):
    with fajl.open("r", encoding="utf-8-sig", newline="") as f:
        
        vidjeno = set()
        jedinstveni = []

        reader = csv.DictReader(f)
        for r in reader:
            kljuc = r["narudzba_id"]
            if kljuc in vidjeno:
                print(f"Duplikat obrisan: {kljuc}")
                continue
            vidjeno.add(kljuc)
            jedinstveni.append(r)
    
    return jedinstveni
