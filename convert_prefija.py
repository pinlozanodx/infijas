# convert_prefija.py

def prefija_a_infija(expresion: str) -> str:
    pila = []
    tokens = expresion.split()[::-1]
    
    for token in tokens:
        if token.isalnum():
            pila.append(token)
        else:
            a = pila.pop()
            b = pila.pop()
            pila.append(f"({a} {token} {b})")
    return pila[0]
