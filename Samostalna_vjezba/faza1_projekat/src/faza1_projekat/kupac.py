import re 

def standardizacija_kupac_id(napomena: str) -> str:
    if not isinstance(napomena, str):
        return ""
    m = re.search(r"#(\d+)", napomena)
    return m.group(1)
