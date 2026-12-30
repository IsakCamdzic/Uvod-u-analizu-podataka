
def standardizacija_naziva_grada(grad: str) -> str:
    if not isinstance(grad, str):
        return None
    
    s = grad.split(",", 1)[0].strip().title()
    return s