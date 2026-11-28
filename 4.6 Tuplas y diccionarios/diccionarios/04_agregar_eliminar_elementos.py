# Unidad 4.6 - Diccionarios: agregar y eliminar
# Objetivo: agregar claves nuevas y quitar pares del diccionario.
# Asignar a una clave nueva agrega un par. del diccionario[clave] elimina un
# par existente; pop(clave) también lo elimina y devuelve su valor.
# Usa "clave in diccionario" para comprobar que existe antes de eliminar.

# Ejemplo 1: agregar contacto.
contacto = {"nombre": "Sol"}
contacto["correo"] = "sol@ejemplo.com"
print(contacto)

# Ejemplo 2: eliminar con del.
frutas = {"pera": 4, "uva": 7, "kiwi": 3}
del frutas["uva"]
print(frutas)

# Ejemplo 3: pop elimina y devuelve el valor.
stock = {"cajas": 12, "bolsas": 20}
cantidad = stock.pop("cajas")
print("Cajas retiradas:", cantidad, "| Inventario:", stock)

# Ejemplo 4: verificar antes de eliminar.
datos = {"turno": "mañana"}
if "turno" in datos:
    del datos["turno"]
print("Datos restantes:", datos)

# Ejercicios resueltos
# 1. Agregar una cantidad nueva.
inventario = {"lápices": 5}
inventario["gomas"] = 3
print(inventario)
# Resultado esperado: {'lápices': 5, 'gomas': 3}

# 2. Retirar un producto con pop().
carrito = {"pan": 2, "jugo": 1}
retirado = carrito.pop("jugo")
print(retirado, carrito)
# Resultado esperado: 1 {'pan': 2}

# Ejercicios propuestos
# 1. Agrega una clave "ciudad" a una ficha. Ejemplo: {'ciudad': 'Lima'}.
# 2. Elimina una materia con del, comprobando antes que exista.
# 3. Usa pop() para retirar una cantidad y mostrar el valor retirado.
#    Ejemplo: Retirado: 4.
#
# Reto: administra una lista de tareas en un diccionario con estado. Agrega una
# tarea, elimina una completada si existe y muestra el diccionario final.
