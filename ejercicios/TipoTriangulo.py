"""
Ejercicio 4: Tipo de Triángulo

Enunciado:
Escribe un algoritmo que determine si un triángulo es isósceles, escaleno o equilátero.
- Equilátero: tres lados iguales
- Isósceles: dos lados iguales
- Escaleno: todos los lados diferentes

Debe mostrar un string con el tipo de triángulo.
Por ejemplo: 'Equilátero', 'Isósceles', 'Escaleno'.

Importante: Antes de determinar el tipo, verifica si las medidas pueden formar un triángulo.
Un triángulo es válido si la suma de dos lados cualesquiera es mayor que el tercer lado.
Si no es un triángulo válido, debe mostrar "No es un triángulo".
""" 

# Escribe tu código aquí
    
def tipoTriangulo (a, b, c):
    if a == b and b == c:
        return "Equilátero"
    elif a == b and c!= a or b == c and a != b or c == a and b != c:
        return "Isósceles"
    elif a!=b and b!=c and a!=c:
        return "Escaleno"
    else:
        return "No es un triángulo"

a = int(input("Escribe el primer lado del triángulo: "))
b = int(input("Escribe el segundo lado del triángulo: "))
c = int(input("Escribe el tercer lado del triángulo: "))    

print("El triángulo es", tipoTriangulo(a, b, c))