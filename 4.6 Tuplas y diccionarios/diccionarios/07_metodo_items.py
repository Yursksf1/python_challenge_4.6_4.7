# Unidad 4.6 - Diccionarios: método items()
# Objetivo: recorrer al mismo tiempo cada clave y su valor.
# items() entrega pares clave-valor. En for clave, valor in diccionario.items()
# Python asigna cada parte a su variable (desempaquetamiento básico).
# Se usa cuando el mensaje debe nombrar el elemento y mostrar su dato.

# Ejemplo 1: observar pares.
capitales = {"Chile": "Santiago", "Perú": "Lima"}
print(capitales.items())

# Ejemplo 2: recorrer clave y valor.
for pais, capital in capitales.items():
    print("La capital de", pais, "es", capital)

# Ejemplo 3: mostrar productos con precio.
precios = {"pan": 2.5, "queso": 4.0}
for producto, precio in precios.items():
    print(producto, "cuesta", precio)

# Ejemplo 4: seleccionar los productos que superan un precio.
for producto, precio in precios.items():
    if precio > 3:
        print("Precio alto:", producto)

# Ejercicios resueltos
# 1. Mostrar cada estudiante y calificación.
notas = {"Mia": 9, "Ian": 7}
for nombre, nota in notas.items():
    print(nombre, "obtuvo", nota)
# Resultado: Mia obtuvo 9; Ian obtuvo 7.

# 2. Mostrar inventario con unidades.
almacen = {"tazas": 4, "platos": 6}
for articulo, unidades in almacen.items():
    print(articulo, ":", unidades)
# Resultado: tazas : 4 y platos : 6.

# Ejercicios propuestos
# 1. Recorre ciudades y países y crea una oración por par.
# 2. Muestra cada producto y precio de una tienda. Marca precios menores a 5.
# 3. Recorre nombre y edad de personas; imprime quienes tienen 18 o más.
#
# Reto: registra tres animales y su alimento. Recorre los pares para imprimir
# una oración por animal y su alimento.
