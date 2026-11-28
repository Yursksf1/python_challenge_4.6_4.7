# Unidad 4.7 - Excepciones: manejo de errores
# Objetivo: evitar que un caso previsto termine el programa sin explicación.
# Manejar un error permite informar qué pasó y decidir qué hacer después.
# try contiene la operación que podría fallar; except indica cómo responder.
# Captura excepciones específicas y mensajes sencillos. No uses un except vacío:
# ocultaría problemas que todavía no sabes resolver.

# Ejemplo 1: permitir que el programa continúe tras una división inválida.
try:
    resultado = 15 / 0
except ZeroDivisionError:
    print("No es posible calcular con divisor cero.")
print("El programa continúa.")

# Ejemplo 2: convertir datos y comunicar la causa.
texto = "veinte"
try:
    edad = int(texto)
except ValueError:
    print("La edad debe escribirse con dígitos.")

# Ejemplo 3: consultar una clave opcional con get para evitar KeyError.
precios = {"pan": 2.0}
precio = precios.get("queso")
if precio is None:
    print("No tenemos queso.")

# Ejemplo 4: comprobar antes de consultar un índice.
filas = ("A", "B", "C")
indice = 4
if 0 <= indice < len(filas):
    print(filas[indice])
else:
    print("Selecciona una posición entre 0 y", len(filas) - 1)

# Ejercicios resueltos
# 1. Una venta solo se calcula si hay unidades.
unidades = 0
try:
    precio_unitario = 3
    print(precio_unitario / unidades)
except ZeroDivisionError:
    print("Indica una cantidad mayor que cero.")
# Resultado esperado: Indica una cantidad mayor que cero.

# 2. Mostrar un mensaje si no se encuentra la persona.
telefonos = {"Luz": "555-0140"}
numero = telefonos.get("Omar")
if numero is None:
    print("No hay teléfono para Omar.")
# Resultado esperado: No hay teléfono para Omar.

# Ejercicios propuestos
# 1. Maneja una conversión incorrecta para una edad e informa el formato.
# 2. Evita consultar una clave de producto que no se encuentre.
# 3. Valida una posición de tupla antes de mostrarla.
#
# Reto: crea un buscador de productos que no falle si el producto no existe y
# explique claramente qué puede hacer el usuario después.
