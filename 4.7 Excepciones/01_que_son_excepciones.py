# Unidad 4.7 - Excepciones: qué son
# Objetivo: distinguir una excepción de un error de sintaxis y reconocer
# por qué aparece durante la ejecución.
# Una excepción es una situación inesperada que Python detecta al ejecutar el
# programa, como dividir entre cero. Un error de sintaxis impide interpretar
# correctamente el código y se detecta antes de ejecutar ese programa.
# Las excepciones pueden manejarse para mostrar un mensaje útil y continuar.

# Ejemplo 1: una operación válida.
print("La suma es:", 4 + 3)

# Ejemplo 2: la causa de la excepción queda capturada.
try:
    resultado = 8 / 0
except ZeroDivisionError:
    print("No se puede dividir entre cero.")

# Ejemplo 3: una conversión puede fallar en tiempo de ejecución.
try:
    cantidad = int("muchos")
except ValueError:
    print("El texto no representa un número entero.")

# Ejemplo 4: un índice depende de los elementos disponibles.
colores = ("rojo", "azul")
try:
    print(colores[4])
except IndexError:
    print("La posición solicitada no existe.")

# Ejercicios resueltos
# 1. Capturar una conversión inválida.
try:
    edad = int("doce")
except ValueError:
    print("Escribe la edad con números.")
# Resultado esperado: Escribe la edad con números.

# 2. Capturar una clave ausente.
precios = {"pan": 2}
try:
    print(precios["leche"])
except KeyError:
    print("No hay precio registrado.")
# Resultado esperado: No hay precio registrado.

# Ejercicios propuestos
# 1. Identifica: ¿un paréntesis sin cerrar es sintaxis o excepción?
# 2. Provoca dentro de try una división entre cero y muestra un mensaje.
# 3. Explica qué dato necesitaría un programa para provocar IndexError.
#
# Reto: crea un programa de operaciones de compra que consulte un precio y
# calcule una cantidad. Maneja una clave ausente y una división entre cero.
