# Soluciones - Unidad 4.7, tipos frecuentes

try:
    int("nueve")
except ValueError:
    print("ValueError")

try:
    print(5 + "3")
except TypeError:
    print("TypeError")

datos = {"agua": 1}
try:
    print(datos["té"])
except KeyError:
    print("KeyError")

try:
    print(("rojo",)[3])
except IndexError:
    print("IndexError")

# Reto: cada caso se captura de forma independiente.
try:
    int("x")
except ValueError:
    print("ValueError: conversión inválida.")
try:
    2 + "2"
except TypeError:
    print("TypeError: tipos incompatibles.")
try:
    4 / 0
except ZeroDivisionError:
    print("ZeroDivisionError: división entre cero.")
try:
    print(nombre_ausente)
except NameError:
    print("NameError: nombre no definido.")
try:
    open("archivo_ausente_estacion.txt", "r")
except FileNotFoundError:
    print("FileNotFoundError: archivo no encontrado.")
