# Unidad 4.6 - Tuplas: inmutabilidad
# Objetivo: comprender por qué no se asigna un nuevo valor a una posición.
# Inmutable significa que, después de crearla, no se puede cambiar, agregar ni
# quitar un elemento. Las listas sí permiten asignar, append() y remove().
# Conviene una tupla para coordenadas o datos de configuración que deben quedar
# fijos. Una asignación como tupla[0] = valor produce TypeError.

# Ejemplo 1: la tupla conserva sus valores.
coordenada = (5, 2)
print("Coordenada fija:", coordenada)
# coordenada[0] = 8  # Descomenta para observar TypeError.

# Ejemplo 2: una lista sí permite modificación.
puntajes = [4, 6, 8]
puntajes[0] = 5
print("Lista actualizada:", puntajes)

# Ejemplo 3: una configuración que no cambia durante el programa.
resolucion = (1920, 1080)
print("Ancho:", resolucion[0], "Alto:", resolucion[1])

# Ejemplo 4: no se puede eliminar un elemento de una tupla.
ingredientes = ("arroz", "frijoles", "maíz")
print("Ingredientes:", ingredientes)
# del ingredientes[1]  # También daría TypeError.

# Ejercicios resueltos
# 1. Escoger una estructura para una fecha de nacimiento.
fecha = (12, 4, 2010)
print("Fecha fija:", fecha)
# Resultado esperado: Fecha fija: (12, 4, 2010)

# 2. Cambiar una lista de productos.
carrito = ["pan", "leche"]
carrito.append("huevos")
print(carrito)
# Resultado esperado: ['pan', 'leche', 'huevos']

# Ejercicios propuestos
# 1. Coordenadas. Objetivo: elegir estructura apropiada. Requisito: representa
#    una ubicación fija como tupla. Ejemplo: (3, 7).
# 2. Lista mutable. Objetivo: observar diferencia. Requisito: crea una lista
#    de tres notas y cambia la primera. Ejemplo: [9, 7, 8].
# 3. Predice el resultado. Objetivo: reconocer inmutabilidad. Requisito: explica
#    qué ocurriría al asignar tupla[0] = 99; no es necesario ejecutar el error.
#
# Reto: guarda en una tupla las dimensiones de un salón. Imprime el área y
# explica por qué las dimensiones podrían representarse con una tupla.
