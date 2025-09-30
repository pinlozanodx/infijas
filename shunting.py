# shunting.py
from utils import PRECEDENCIA, es_operador

def infija_a_postfija(expresion: str) -> str:
    salida, pila = [], []
    tokens = expresion.split()

    for token in tokens:
        if token.isalnum():  # operandos
            salida.append(token)
        elif es_operador(token):
            while (pila and pila[-1] != '(' and
                   PRECEDENCIA[pila[-1]] >= PRECEDENCIA[token]):
                salida.append(pila.pop())
            pila.append(token)
        elif token == '(':
            pila.append(token)
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            pila.pop()
    
    while pila:
        salida.append(pila.pop())

    return " ".join(salida)

def infija_a_prefija(expresion: str) -> str:
    tokens = expresion.split()[::-1]
    
    # Cambiar paréntesis
    for i in range(len(tokens)):
        if tokens[i] == '(':
            tokens[i] = ')'
        elif tokens[i] == ')':
            tokens[i] = '('
    
    postfija = infija_a_postfija(" ".join(tokens))
    return " ".join(postfija.split()[::-1])
