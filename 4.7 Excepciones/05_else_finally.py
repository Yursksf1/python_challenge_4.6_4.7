# Unidad 4.7 - Excepciones: else y finally
# Objetivo: diferenciar los bloques else y finally en un manejo de errores.
# else se ejecuta solamente si el bloque try no produjo excepción.
# finally se ejecuta siempre, haya ocurrido un error o no. Puede servir para
# mostrar un cierre o liberar un recurso; aquí se usa con mensajes sencillos.
# Ambos van después de try y except; else se coloca antes de finally.

# Ejemplo 1: conversión correcta: ocurre else y finally.
try:
    numero = int("12")
except ValueError:
    print("No se pudo convertir.")
else:
    print("Conversión correcta:", numero)
finally:
    print("Fin de la operación.")

# Ejemplo 2: conversión incorrecta: except y finally, pero no else.
try:
    numero = int("doce")
except ValueError:
    print("Usa dígitos para escribir el número.")
else:
    print("El número es", numero)
finally:
    print("Revisión terminada.")

# Ejemplo 3: cálculo correcto.
try:
    resultado = 20 / 4
except ZeroDivisionError:
    print("No se divide entre cero.")
else:
    print("Resultado:", resultado)
finally:
    print("Calculadora cerrada.")

# Ejemplo 4: incluso un divisor cero ejecuta finally.
try:
    resultado = 20 / 0
except ZeroDivisionError:
    print("Divisor no válido.")
finally:
    print("Se revisó la operación.")

# Ejercicios resueltos
# 1. Usa else para mostrar el resultado de una conversión exitosa.
try:
    edad = int("16")
except ValueError:
    print("Edad no válida.")
else:
    print("Edad:", edad)
# Resultado esperado: Edad: 16

# 2. Usa finally para informar que termina el intento.
try:
    print(5 / 0)
except ZeroDivisionError:
    print("No se pudo dividir.")
finally:
    print("Intento finalizado.")
# Resultado esperado: ambos mensajes aparecen.

# Ejercicios propuestos
# 1. Convierte "25" a entero: informa éxito en else y cierre en finally.
# 2. Repite con texto inválido; observa que else no se ejecuta y finally sí.
# 3. Realiza una división con manejo de error y un mensaje final.
#
# Reto: crea un cálculo de precio por persona con try, except, else y finally;
# usa mensajes distintos para éxito, división inválida y cierre.
