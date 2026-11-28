# Soluciones - Unidad 4.7, qué son las excepciones

print("Un paréntesis sin cerrar es un error de sintaxis.")

try:
    total = 10 / 0
except ZeroDivisionError:
    print("No se puede dividir entre cero.")

print("IndexError puede ocurrir al pedir una posición que no existe.")

# Reto: se controlan las dos situaciones posibles.
precios = {"pan": 2.0}
try:
    precio = precios["jugo"]
    cantidad = 0
    print(precio / cantidad)
except KeyError:
    print("Ese producto no tiene precio registrado.")
except ZeroDivisionError:
    print("La cantidad no puede ser cero.")
