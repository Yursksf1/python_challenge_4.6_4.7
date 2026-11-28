# Soluciones - Unidad 4.7, errores durante la ejecución

try:
    cantidad = int("4.5")
except ValueError:
    print("4.5 no es un entero escrito sin decimales.")

animales = ("perro", "gato")
try:
    print(animales[3])
except IndexError:
    print("No existe el índice 3.")

menu = {"agua": 1}
try:
    print(menu["té"])
except KeyError:
    print("No existe el precio de té.")

# Reto: cada operación tiene su propio control.
try:
    print(int("muchos"))
except ValueError:
    print("Conversión incorrecta.")
try:
    print(animales[8])
except IndexError:
    print("Posición inexistente.")
try:
    print(menu["café"])
except KeyError:
    print("Clave ausente.")
