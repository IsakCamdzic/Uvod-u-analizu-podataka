from datetime import datetime

def parser_datuma(datum: str):
    formati = ["%Y/%m/%d", "%d/%m/%Y", "%d-%m-%y", "%m-%d-%y"]
    s = datum.strip()
    for fmt in formati:
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None