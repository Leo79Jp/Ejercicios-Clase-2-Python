"""
Ejercicio 1: Número Positivo o Negativo

Enunciado:
Escribe un algoritmo que determine si un número es positivo, negativo o cero.
Además, debe determinar si el número es par o impar.

Debe mostrar un string con el formato:
'signo, paridad' (por ejemplo: 'positivo, par')
"""

# Escribe tu código aquí
numero = int(input("Escribe un número: "))

def parImpar (N):
    if N % 2 == 0:
        return "par"
    else:    
        return "impar"
        
def numeroSigno (N):
    if N > 0:
        return "positivo"
    elif N < 0:
        return "negativo"
    else:
        return "cero"

print('El número', + numero, 'es', numeroSigno(numero), 'y es', parImpar(numero))
        
