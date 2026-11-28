# Soluciones - Unidad 4.6, tuplas: recorrido

compras = ("pan", "fruta", "agua")
for compra in compras:
    print(compra)

numeros = (3, 4, 7, 10)
for numero in numeros:
    if numero % 2 == 0:
        print(numero)

calificaciones = (6, 8, 10)
suma = 0
for calificacion in calificaciones:
    suma = suma + calificacion
print("Promedio:", suma / len(calificaciones))

ventas = (80, 120, 100, 95, 150)
alcanzan_meta = 0
for venta in ventas:
    print("Venta:", venta)
    if venta >= 100:
        alcanzan_meta = alcanzan_meta + 1
print("Ventas que alcanzan la meta:", alcanzan_meta)
