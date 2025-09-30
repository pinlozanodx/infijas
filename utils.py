# utils.py

PRECEDENCIA = {
    '+': 1, '-': 1,
    '*': 2, '/': 2,
    '^': 3
}

def es_operador(c):
    return c in PRECEDENCIA
