# Soluciones - Unidad 4.6, diccionarios: values()

inventario = {"a": 2, "b": 4, "c": 5}
total = 0
for cantidad in inventario.values():
    total = total + cantidad
print(total)

precios = {"pan": 4.5, "leche": 8, "café": 12}
cantidad_bajos = 0
for precio in precios.values():
    if precio < 10:
        cantidad_bajos = cantidad_bajos + 1
print(cantidad_bajos)

temperaturas = {"mañana": 17, "tarde": 22}
for temperatura in temperaturas.values():
    print(temperatura)

ventas = {"pan": 8, "leche": 3, "fruta": 7}
total = 0
mayores = 0
for cantidad in ventas.values():
    total = total + cantidad
    if cantidad > 5:
        mayores = mayores + 1
print("Unidades vendidas:", total, "| Cantidades mayores a 5:", mayores)
