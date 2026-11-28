# Unidad 4.7 - Excepciones: tipos frecuentes
# Objetivo: reconocer siete excepciones comunes y sus causas.
# ValueError: valor con formato no válido. TypeError: operación entre tipos
# incompatibles. ZeroDivisionError: división por cero. IndexError: índice
# inexistente. KeyError: clave ausente. NameError: nombre no definido.
# FileNotFoundError: archivo que no se encuentra. Hay más excepciones; no hace
# falta memorizarlas todas. Lee el mensaje y consulta la documentación si aparece
# una nueva. Los ejemplos se capturan para que este archivo termine normalmente.

# Ejemplo 1: ValueError, conversión con texto incompatible.
try:
    int("sol")
except ValueError:
    print("ValueError: 'sol' no es un entero.")

# Ejemplo 2: TypeError, sumar texto y número.
try:
    print("edad: " + 12)
except TypeError:
    print("TypeError: convierte el dato o separa los valores al imprimir.")

# Ejemplo 3: ZeroDivisionError.
try:
    print(3 / 0)
except ZeroDivisionError:
    print("ZeroDivisionError: divisor cero.")

# Ejemplo 4: IndexError y KeyError.
try:
    print(("a", "b")[5])
except IndexError:
    print("IndexError: índice inexistente.")
try:
    print({"agua": 1}["jugo"])
except KeyError:
    print("KeyError: clave inexistente.")

# Ejercicios resueltos
# 1. NameError: nombre escrito pero no definido.
try:
    print(variable_sin_definir)
except NameError:
    print("NameError: el nombre no fue definido.")
# Resultado esperado: NameError: el nombre no fue definido.

# 2. FileNotFoundError: buscar un archivo con nombre que no existe.
try:
    archivo = open("archivo_que_no_existe_4_7.txt", "r")
    archivo.close()
except FileNotFoundError:
    print("FileNotFoundError: no se encontró el archivo.")
# Resultado esperado: FileNotFoundError: no se encontró el archivo.

# Ejercicios propuestos
# 1. Provoca ValueError con int("nueve") y muestra su nombre.
# 2. Provoca TypeError al combinar un número con texto en una operación.
# 3. Consulta una clave ausente y captura KeyError. Añade IndexError como prueba.
#
# Reto: diseña una pequeña "estación de diagnóstico" con cinco operaciones
# seguras (cada error capturado por separado), incluyendo NameError y
# FileNotFoundError. Explica el tipo de cada excepción en pantalla.
