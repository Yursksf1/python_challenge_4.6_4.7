# Unidad 4.7 - Excepciones: errores durante la ejecución
# Objetivo: reconocer situaciones que producen excepciones al ejecutar.
# El programa puede tener sintaxis correcta y aun así recibir un dato imposible.
# División entre cero: ZeroDivisionError; conversión inválida: ValueError;
# índice inexistente: IndexError; clave inexistente: KeyError.
# Se captura cada caso específico para no ocultar errores diferentes.

# Ejemplo 1: división entre cero.
try:
    print(12 / 0)
except ZeroDivisionError:
    print("Error: el divisor debe ser distinto de cero.")

# Ejemplo 2: conversión de texto a número.
try:
    numero = int("dos")
except ValueError:
    print("Error: el texto no se puede convertir a entero.")

# Ejemplo 3: índice que supera la longitud.
dias = ("lunes", "martes")
try:
    print(dias[5])
except IndexError:
    print("Error: no existe esa posición.")

# Ejemplo 4: clave no registrada.
inventario = {"arroz": 4}
try:
    print(inventario["fruta"])
except KeyError:
    print("Error: no existe esa clave.")

# Ejercicios resueltos
# 1. Validar división.
divisor = 0
try:
    print(20 / divisor)
except ZeroDivisionError:
    print("El divisor no puede ser cero.")
# Resultado esperado: El divisor no puede ser cero.

# 2. Consultar clave.
agenda = {"Eva": "555-0100"}
try:
    print(agenda["Noa"])
except KeyError:
    print("Contacto no encontrado.")
# Resultado esperado: Contacto no encontrado.

# Ejercicios propuestos
# 1. Convierte "4.5" con int() y captura el error. Explica por qué falla.
# 2. Consulta el índice 3 de una tupla de dos animales; captura IndexError.
# 3. Busca la clave "té" en un diccionario que solo tiene "agua".
#
# Reto: procesa una lista pequeña de datos y prueba, por separado, una
# conversión incorrecta, una posición inexistente y una clave ausente.
