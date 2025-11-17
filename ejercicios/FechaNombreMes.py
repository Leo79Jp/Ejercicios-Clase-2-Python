"""
Ejercicio 5: Fecha con Nombre del Mes

Enunciado:
Escribe un algoritmo que reciba una fecha en formato numérico (día, mes, año)
y muestre la misma fecha con el nombre del mes en lugar del número.

Por ejemplo, si recibe 15, 3, 2023, debe mostrar "15 de marzo de 2023".

Debe mostrar un string con la fecha formateada.
"""

# Escribe tu código aquí
fecha = 15, 3, 2023
meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
dia = fecha[0]
mes = meses[fecha[1] - 1]
año = fecha[2]  
print(str(dia) + " de " + str(mes) + " de " + str(año))