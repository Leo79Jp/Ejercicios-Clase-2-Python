"""
Ejercicio 9: Calificación de Estudiante

Enunciado:
Asignar una calificación a un estudiante
según su nota de examen final:

- Entre 0 y 59: "F"
- Entre 60 y 69: "D"
- Entre 70 y 79: "C"
- Entre 80 y 89: "B"
- Entre 90 y 100: "A"

Si la nota está fuera del rango 0-100, debe mostrar "Nota inválida".

"""    

# Escribe tu código aquí
nota = int(input("Escribe la nota: "))
 
if nota < 0 or nota > 100:
    print("Nota inválida")
else:
    if nota >= 90:
        print("La calificación es: A")
    elif nota >= 80:
        print("La calificación es: B")
    elif nota >= 70:
        print("La calificación es: C")
    elif nota >= 60:
        print("La calificación es: D")
    elif nota >= 50:
        print("La calificación es: E")  
    else:
        print("La calificación es: F")
        
        