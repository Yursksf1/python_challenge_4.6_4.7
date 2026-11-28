# Unidad 4.6 - Diccionarios: método values()
# Objetivo: obtener y recorrer los valores guardados.
# values() ofrece los valores sin sus claves. Un for visita cada valor.
# Es útil para sumar existencias o revisar calificaciones. Si necesitas saber
# a qué elemento pertenece el valor, recorre items() en vez de values().

# Ejemplo 1: consultar valores.
stock = {"peras": 5, "uvas": 8, "limones": 4}
print(stock.values())

# Ejemplo 2: recorrer cantidades.
for cantidad in stock.values():
    print("Cantidad:", cantidad)

# Ejemplo 3: sumar existencias.
total = 0
for cantidad in stock.values():
    total = total + cantidad
print("Total de frutas:", total)

# Ejemplo 4: contar calificaciones aprobatorias.
notas = {"Rocío": 8, "Dani": 6, "Teo": 9}
aprobadas = 0
for nota in notas.values():
    if nota >= 7:
        aprobadas = aprobadas + 1
print("Aprobadas:", aprobadas)

# Ejercicios resueltos
# 1. Sumar unidades.
almacen = {"cajas": 3, "bolsas": 7}
total = 0
for unidades in almacen.values():
    total = total + unidades
print(total)
# Resultado esperado: 10

# 2. Encontrar si hay una calificación perfecta.
resultados = {"Ana": 10, "Paz": 8}
for resultado in resultados.values():
    if resultado == 10:
        print("Hay una nota perfecta.")
# Resultado esperado: Hay una nota perfecta.

# Ejercicios propuestos
# 1. Suma las cantidades de un inventario. Ejemplo: 2, 4 y 5 -> 11.
# 2. Cuenta precios inferiores a 10. Ejemplo: 4.5 y 8 -> 2.
# 3. Muestra cada valor de un diccionario de temperaturas.
#
# Reto: procesa ventas guardadas como pares producto:cantidad. Calcula el total
# vendido y cuenta cuántas cantidades superan 5.
