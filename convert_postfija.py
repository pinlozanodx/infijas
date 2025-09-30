# convert_postfija.py

def postfija_a_infija(expresion: str) -> str:
    pila = []
    tokens = expresion.split()
    
    for token in tokens:
        if token.isalnum():
            pila.append(token)
        else:
            b = pila.pop()
            a = pila.pop()
            pila.append(f"({a} {token} {b})")
    return pila[0]
