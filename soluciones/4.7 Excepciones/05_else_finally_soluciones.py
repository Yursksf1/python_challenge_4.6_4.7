# Soluciones - Unidad 4.7, else y finally

try:
    numero = int("25")
except ValueError:
    print("Conversión incorrecta.")
else:
    print("Conversión correcta:", numero)
finally:
    print("Cierre del primer intento.")

try:
    numero = int("veinticinco")
except ValueError:
    print("Conversión incorrecta.")
else:
    print("Conversión correcta:", numero)
finally:
    print("Cierre del segundo intento.")

try:
    print(8 / 0)
except ZeroDivisionError:
    print("No se puede dividir entre cero.")
finally:
    print("Cálculo revisado.")

# Reto: precio total dividido por cantidad de personas.
total = 24
personas = 4
try:
    por_persona = total / personas
except ZeroDivisionError:
    print("Debe participar al menos una persona.")
else:
    print("Cada persona paga:", por_persona)
finally:
    print("Fin del cálculo.")
