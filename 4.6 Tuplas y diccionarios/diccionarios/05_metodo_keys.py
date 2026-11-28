# Unidad 4.6 - Diccionarios: método keys()
# Objetivo: obtener y recorrer las claves de un diccionario.
# keys() ofrece las claves existentes. Puede recorrerse directamente con for.
# Las claves son las etiquetas de los datos; no son los valores.
# Se usa para listar categorías, productos o nombres registrados.

# Ejemplo 1: obtener claves.
precios = {"pan": 2, "leche": 3, "arroz": 4}
print(precios.keys())

# Ejemplo 2: imprimir cada producto.
for producto in precios.keys():
    print("Producto:", producto)

# Ejemplo 3: comprobar si una clave está en el diccionario.
if "leche" in precios.keys():
    print("Hay leche en el catálogo.")

# Ejemplo 4: contar claves mediante recorrido.
conteo = 0
for clave in precios.keys():
    conteo = conteo + 1
print("Productos registrados:", conteo)

# Ejercicios resueltos
# 1. Mostrar nombres de estudiantes.
grupo = {"Ana": 8, "Luis": 9}
for nombre in grupo.keys():
    print(nombre)
# Resultado: Ana y Luis, cada cual en una línea.

# 2. Buscar una habitación.
habitaciones = {"cocina": 1, "sala": 2}
if "sala" in habitaciones.keys():
    print("Sala registrada")
# Resultado esperado: Sala registrada

# Ejercicios propuestos
# 1. Recorre las claves de un diccionario de libros. Ejemplo: imprime cada título.
# 2. Cuenta cuántas claves tiene una agenda mediante for. Ejemplo: 3 contactos.
# 3. Comprueba si "agua" es una clave de un menú y muestra un mensaje.
#
# Reto: en un inventario, muestra los nombres de productos y cuántos productos
# (claves) hay registrados.
