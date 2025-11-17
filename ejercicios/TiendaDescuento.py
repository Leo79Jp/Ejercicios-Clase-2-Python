"""
Ejercicio 8: Tienda de Descuento

Enunciado:
Una tienda de descuento realiza una promoción en la cual el cliente saca
una bolita de color al momento de pagar. Según el color de la bolita,
el cliente obtendrá un descuento sobre el valor de su compra:

- Bolita blanca: 0% de descuento
- Bolita verde: 10% de descuento
- Bolita amarilla: 25% de descuento
- Bolita azul: 50% de descuento
- Bolita roja: 100% de descuento

Escribe un algoritmo que calcule el monto final a pagar por el cliente,
según el valor de la compra y el color de la bolita.

Debe mostrar el monto final a pagar.
"""

# Escribe tu código aquí
monto = float(input("Escribe el monto de la compra: "))
bolita = input("Escribe el color de la bolita: ")

def descuento (monto, bolita):
    if bolita == "blanca":
        return monto * 0
    elif bolita == "verde":
        return monto - (monto * 0.1) 
    elif bolita == "amarilla":
        return monto(monto * 0.25)
    elif bolita == "azul":
        return monto - (monto * 0.5)
    elif bolita == "roja":
        return monto - (monto * 1)
    else:
        return "Error"    

print("El monto final a pagar es:", descuento(monto, bolita))
