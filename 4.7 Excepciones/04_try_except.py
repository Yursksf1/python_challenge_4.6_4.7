# Unidad 4.7 - Excepciones: try y except
# Objetivo: capturar una o más excepciones específicas.
# try: operaciones que podrían fallar. except TipoError: respuesta a ese caso.
# Pueden escribirse varios except para distinguir causas. Se muestran mensajes
# comprensibles; el bloque try debe ser pequeño para capturar solo lo previsto.
# Evita capturar Exception sin necesidad: puede esconder errores de programación.

# Ejemplo 1: capturar una conversión.
try:
    cantidad = int("tres")
except ValueError:
    print("Escribe la cantidad como número entero.")

# Ejemplo 2: manejar errores diferentes.
try:
    numero = int("0")
    resultado = 10 / numero
except ValueError:
    print("El dato debe ser numérico.")
except ZeroDivisionError:
    print("El número no puede ser cero.")

# Ejemplo 3: un segundo dato válido permite hacer el cálculo.
try:
    numero = int("4")
    print("Doble:", 10 / numero)
except ValueError:
    print("Se necesita un entero.")
except ZeroDivisionError:
    print("No se divide entre cero.")

# Ejemplo 4: recorrer elementos y capturar posición inválida.
colores = ("rojo", "verde")
try:
    print(colores[2])
except IndexError:
    print("Elige un color que exista.")

# Ejercicios resueltos
# 1. Capturar ValueError al convertir una cantidad.
try:
    cantidad = int("cinco")
except ValueError:
    print("Cantidad inválida.")
# Resultado esperado: Cantidad inválida.

# 2. Capturar KeyError de manera específica.
precios = {"pan": 2}
try:
    print(precios["arroz"])
except KeyError:
    print("No existe el precio solicitado.")
# Resultado esperado: No existe el precio solicitado.

# Ejercicios propuestos
# 1. Captura ZeroDivisionError al dividir el costo entre cero personas.
# 2. Escribe dos except: uno para int("x") y otro para una división por cero.
# 3. Accede a una posición ausente de una tupla y muestra un mensaje amable.
#
# Reto: realiza una conversión a entero y úsala como divisor; maneja tanto
# ValueError como ZeroDivisionError con respuestas diferentes.
