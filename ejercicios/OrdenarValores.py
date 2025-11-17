"""
Ejercicio 3: Ordenar Valores

Enunciado:
Escribe un algoritmo que reciba tres valores diferentes y los muestre
ordenados de menor a mayor separados por comas y un espacio.

Debe mostrar un string con los tres valores ordenados separados por comas.
Por ejemplo: '1, 2, 3'
"""

# Escribe tu código aquí
a = int(input("Escribe el primer valor: "))
b = int(input("Escribe el segundo valor: "))
c = int(input("Escribe el tercer valor: "))

def ordenarValores (a, b, c):
    if a < b and a < c and b < c:
        return f'{a}, {b}, {c}'
    elif a < b and a < c and c < b:
        return f'{a}, {c}, {b}'
    elif b < a and b < c and a < c:
        return f'{b}, {a}, {c}'
    elif b < a and b < c and c < a:
        return f'{b}, {c}, {a}'
    elif c < a and c < b and b < a:
        return f'{c}, {b}, {a}'
    else:
        return f'{c}, {a}, {b}'

print("Los valores ingresados ordenados de menor a mayor son: '", ordenarValores(a, b, c),"'")
