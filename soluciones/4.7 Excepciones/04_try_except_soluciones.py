# Soluciones - Unidad 4.7, try y except

try:
    costo = 12 / 0
except ZeroDivisionError:
    print("Debe haber al menos una persona.")

try:
    valor = int("x")
    print(10 / valor)
except ValueError:
    print("Escribe un número entero.")
except ZeroDivisionError:
    print("El divisor no puede ser cero.")

opciones = ("té", "agua")
try:
    print(opciones[5])
except IndexError:
    print("Esa opción no existe. Elige té o agua.")

texto = "0"
try:
    divisor = int(texto)
    print(20 / divisor)
except ValueError:
    print("El dato debe ser un entero.")
except ZeroDivisionError:
    print("El divisor debe ser distinto de cero.")
