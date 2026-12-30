from collections import defaultdict
import csv
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path

# /home/isak/Documents/Fakultet/Uvod u analizu podataka/Samostalna_vjezba/faza1_projekat
ROOT_DIR = Path(__file__).resolve().parent.parent.parent

PROCESSED_DIR = ROOT_DIR / "data" / "processed"

izlaz = PROCESSED_DIR / "clean_sales.csv"
izvjestaj = PROCESSED_DIR / "report.json"


def zaokruzi_2(vrijednost: Decimal) -> float:
    return float(vrijednost.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


ukupan_prihod = Decimal("0.00")
jedinstveni_kupci: set[str] = set()
gradovi_statistika: dict[str, dict[str, Decimal | int]] = defaultdict(
    lambda: {"ukupan_promet": Decimal("0.00"), "broj_narudzbi": 0}
)
broj_validnih_redova = 0

with izlaz.open("r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for red in reader:
        broj_validnih_redova += 1

        grad = red["grad"].strip()
        iznos = Decimal(red["iznos"].strip())
        kupac_id = red["kupac_id"].strip()

        ukupan_prihod += iznos
        jedinstveni_kupci.add(kupac_id)

        gradovi_statistika[grad]["ukupan_promet"] += iznos
        gradovi_statistika[grad]["broj_narudzbi"] += 1

sazetak_po_gradu = [
    {
        "grad": grad,
        "ukupan_promet": zaokruzi_2(stat["ukupan_promet"]),
        "broj_narudzbi": stat["broj_narudzbi"],
        "prosjek": zaokruzi_2(stat["ukupan_promet"] / stat["broj_narudzbi"]),
    }
    for grad, stat in sorted(
        gradovi_statistika.items(),
        key=lambda item: item[1]["ukupan_promet"],
        reverse=True,
    )
]

lista_kupaca = sorted(jedinstveni_kupci)

report_data = {
    "broj_validnih_redova": broj_validnih_redova,
    "ukupan_validan_prihod": zaokruzi_2(ukupan_prihod),
    "broj_jedinstvenih_kupaca": len(jedinstveni_kupci),
    "jedinstveni_kupci": lista_kupaca,
    "po_gradu": sazetak_po_gradu,
}

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
with izvjestaj.open("w", encoding="utf-8") as f:
    json.dump(report_data, f, ensure_ascii=False, indent=2)

print(
    f"Validnih redova: {broj_validnih_redova} | "
    f"Prihod: {ukupan_prihod:.2f} | "
    f"Kupaca ({len(jedinstveni_kupci)}): {lista_kupaca}"
)