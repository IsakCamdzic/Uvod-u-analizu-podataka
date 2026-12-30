
def standardizacija_iznosa(iznos: str) -> float | None:
    if not isinstance(iznos, str):
        return None

    s = iznos.strip()
    if not s or s.upper() in {"N/A", "NA", "NONE", "-"}:
        return None

    s = s.replace("KM", "").replace("BAM", "").strip()

    # Evropski format: 1.250,50 -> 1250.50
    if "." in s and "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")

    try:
        return float(s)
    except ValueError:
        return None