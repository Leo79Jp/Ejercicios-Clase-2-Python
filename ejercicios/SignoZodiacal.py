"""
Ejercicio 6: Signo Zodiacal

Enunciado:
Escribe un algoritmo que determine el signo zodiacal de una persona
según su fecha de nacimiento (día y mes).

- Aries: 21 de marzo - 19 de abril
- Tauro: 20 de abril - 20 de mayo
- Géminis: 21 de mayo - 20 de junio
- Cáncer: 21 de junio - 22 de julio
- Leo: 23 de julio - 22 de agosto
- Virgo: 23 de agosto - 22 de septiembre
- Libra: 23 de septiembre - 22 de octubre
- Escorpio: 23 de octubre - 21 de noviembre
- Sagitario: 22 de noviembre - 21 de diciembre
- Capricornio: 22 de diciembre - 19 de enero
- Acuario: 20 de enero - 18 de febrero
- Piscis: 19 de febrero - 20 de marzo

Debe mostrar un string con el signo zodiacal. Por ejemplo: 'Aries', 'Tauro', 'Géminis', 'Cáncer', 'Leo', 'Virgo', 'Libra', 'Escorpio', 'Sagitario', 'Capricornio', 'Acuario', 'Piscis'.
"""

# Escribe tu código aquí

# Aries: (21 de marzo - 19 de abril)
# Tauro: (20 de abril - 20 de mayo)
# Géminis: (21 de mayo - 20 de junio)
# Cáncer: (21 de junio - 22 de julio)
# Leo: (23 de julio - 22 de agosto)
# Virgo: (23 de agosto - 22 de septiembre)
# Libra: (23 de septiembre - 22 de octubre)
# Escorpio: (23 de octubre - 21 de noviembre)
# Sagitario: (22 de noviembre - 21 de diciembre)
# Capricornio: (22 de diciembre - 19 de enero)
# Acuario: (20 de enero - 18 de febrero)
# Piscis: (19 de febrero - 20 de marzo)

dia = int(input("Escribe el día de nacimiento: "))
mes = int(input("Escribe el mes de nacimiento: "))

def signoZodiacal (dia, mes):
    if dia >= 21 and mes == 3 or dia <= 19 and mes == 4:
        return "Aries"
    elif dia >= 20 and mes == 4 or dia <= 20 and mes == 5:
        return "Tauro"
    elif dia >= 21 and mes == 5 or dia <= 20 and mes == 6:
        return "Géminis"
    elif dia >= 21 and mes == 6 or dia <= 22 and mes == 7:
        return "Cáncer"
    elif dia >= 23 and mes == 7 or dia <= 22 and mes == 8:
        return "Leo"
    elif dia >= 23 and mes == 8 or dia <= 22 and mes == 9:
        return "Virgo"
    elif dia >= 23 and mes == 9 or dia <= 22 and mes == 10:
        return "Libra"
    elif dia >= 23 and mes == 10 or dia <= 21 and mes == 11:
        return "Escorpio"
    elif dia >= 22 and mes == 11 or dia <= 21 and mes == 12:
        return "Sagitario"
    elif dia >= 22 and mes == 12 or dia <= 19 and mes == 1:
        return "Capricornio"
    elif dia >= 20 and mes == 1 or dia <= 18 and mes == 2:
        return "Acuario"
    elif dia >= 19 and mes == 2 or dia <= 20 and mes == 3:
        return "Piscis"
    else:
        return "Error"

print("El signo zodiacal de la persona es:", signoZodiacal(dia, mes))