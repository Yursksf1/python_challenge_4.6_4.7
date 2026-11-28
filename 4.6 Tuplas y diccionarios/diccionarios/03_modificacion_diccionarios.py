# Unidad 4.6 - Diccionarios: modificación
# Objetivo: actualizar el valor asociado a una clave que ya existe.
# La asignación diccionario[clave] = nuevo_valor reemplaza el valor anterior.
# La clave permanece igual. Es útil para actualizar datos de un registro.
# Si la clave no existía, la asignación la agrega; aquí nos enfocamos en cambios.

# Ejemplo 1: actualizar un precio.
precios = {"pan": 2.0, "leche": 3.0}
precios["pan"] = 2.25
print(precios)

# Ejemplo 2: corregir información de una estudiante.
estudiante = {"nombre": "Mila", "grupo": "A", "promedio": 7.5}
estudiante["promedio"] = 8.1
print("Nuevo promedio:", estudiante["promedio"])

# Ejemplo 3: actualizar existencias.
inventario = {"cuadernos": 10}
inventario["cuadernos"] = inventario["cuadernos"] - 2
print("Quedan:", inventario["cuadernos"])

# Ejemplo 4: hacer una actualización condicional.
puntajes = {"equipo_rojo": 12, "equipo_azul": 9}
if puntajes["equipo_azul"] < 10:
    puntajes["equipo_azul"] = 10
print(puntajes)

# Ejercicios resueltos
# 1. Actualizar el estado de una tarea.
tarea = {"nombre": "leer", "terminada": False}
tarea["terminada"] = True
print(tarea)
# Resultado esperado: {'nombre': 'leer', 'terminada': True}

# 2. Descontar una unidad vendida.
stock = {"tazas": 6}
stock["tazas"] = stock["tazas"] - 1
print("Stock:", stock["tazas"])
# Resultado esperado: Stock: 5

# Ejercicios propuestos
# 1. Cambia el precio de una fruta. Ejemplo: precio pasa de 1.2 a 1.5.
# 2. Actualiza la edad en una ficha. Ejemplo: Edad: 16.
# 3. Descuenta dos unidades del inventario y muestra las restantes.
#    Ejemplo con 9 unidades: 7.
#
# Reto: lleva los puntos de dos equipos en un diccionario. Agrega cinco puntos
# al equipo que ganó una ronda y muestra el puntaje actualizado.
