"""
Ejercicio 7: Costo de Internación

Enunciado:
Un hospital necesita calcular el costo total de internación de un paciente
según el tipo de enfermedad que padece.

- Tipo 1: El costo base diario es $425. Enfermedades asociadas: resfríos, gripes.
- Tipo 2: El costo base diario es $800. Enfermedades asociadas: traumatismo, fracturas.
- Tipo 3: El costo base diario es $1500. Enfermedades asociadas: afecciones cardíacas.

Además:
- Si el paciente tiene entre 14 y 22 años (inclusive), se aplica un recargo del 10%.
- Si el paciente tiene más de 22 años, se aplica un recargo del 20%.

Debe mostrar el costo total de internación (costo diario ajustado * días).
"""

# Escribe tu código aquí
edad = int(input("Escribe su edad: "))
recargo = 0
if edad < 14:
    recargo = 1
else:
    if edad >= 14 and edad <= 22:
        recargo = recargo + 1.1
    elif edad > 22:
        recargo = recargo + 1.2
    
tipo = int(input("Escribe el numero de su tipo de enfermedad, tiene que ser 1, 2 o 3: "))

dias = int(input("Escribe el numero de días de internación: "))

if tipo<1 or tipo>3:
    print("El tipo de enfermedad no es correcto")
else:
    if tipo == 1:
        costo_diario = 425 * recargo 
        costo_total = costo_diario * dias
        print("El costo diario es: " + str(round(costo_diario, 2)))
        print("El costo total es: " + str(round(costo_total, 2)))
    elif tipo == 2:
        costo_diario = 800 * recargo * dias
        costo_total = costo_diario * dias
        print("El costo diario es: " + str(round(costo_diario, 2)))
        print("El costo total es: " + str(round(costo_total, 2)))
    elif tipo == 3:
        costo_diario = 1500 * recargo * dias
        costo_total = costo_diario * dias
        print("El costo diario es: " + str(round(costo_diario, 2)))
        print("El costo total es: " + str(round(costo_total, 2)))
