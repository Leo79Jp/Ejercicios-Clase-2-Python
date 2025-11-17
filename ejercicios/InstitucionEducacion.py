"""
Ejercicio 2: Institución de Educación

Enunciado:
Una institución educativa necesita un programa que determine el estado de los
estudiantes según su nota de presentación y su carrera.

- Para estudiantes de carrera diurna:
  - Si la nota es mayor o igual a 4.0, el estado es "Aprobado"
  - Si la nota es menor a 4.0, el estado es "Reprobado"

- Para estudiantes de carrera vespertina:
  - Si la nota es mayor o igual a 4.0, el estado es "Aprobado"
  - Si la nota está entre 3.5 y 3.9, el estado es "Recuperación"
  - Si la nota es menor a 3.5, el estado es "Reprobado"

El algoritmo debe mostrar el estado del estudiante como un string.
"""

# Escribe tu código aquí
tipoCarrera = input("Escribe su carrera (1 = diurna, 2 = vespertina): ")
nota = float(input("Escribe su nota: "))

if tipoCarrera == "1":
    if nota >= 4.0:
        estado = "Aprobado"
    else:
        estado = "Reprobado"
elif tipoCarrera == "2":
    if nota >= 4.0:
        estado = "Aprobado"
    elif nota >= 3.5 and nota <= 3.9:
        estado = "Recuperación"
    else:
        estado = "Reprobado"
else:
    print("La carrera no es correcta")

print("El estado del estudiante es: " + estado, "para la carrera " + tipoCarrera)