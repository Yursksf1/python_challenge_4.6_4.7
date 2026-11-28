# Unidad 4.6 - Tuplas: índices
# Objetivo: localizar elementos mediante posiciones positivas y negativas.
# El índice positivo empieza en 0; el negativo empieza en -1 desde el final.
# La posición es índice + 1 cuando se cuenta desde el inicio. La tupla conserva
# el orden y no cambia al consultarla; no es lo mismo que una clave de diccionario.
# Sintaxis: tupla[indice]. Un índice fuera del rango produce IndexError.

# Ejemplo 1: índices positivos.
frutas = ("manzana", "pera", "mango", "uva")
print(frutas[0], frutas[2])

# Ejemplo 2: índices negativos.
print("Primera:", frutas[0], "| Última:", frutas[-1])

# Ejemplo 3: ubicar una calificación por su posición.
calificaciones = (7.5, 9.0, 8.2)
print("Segunda calificación:", calificaciones[1])

# Ejemplo 4: comprobar el índice antes de consultar.
posicion = 8
if posicion < len(frutas):
    print(frutas[posicion])
else:
    print("Esa posición no existe en la tupla.")
# No pruebes frutas[8] directamente: detendría el programa con IndexError.

# Ejercicios resueltos
# 1. Mostrar el primer y último animal.
animales = ("perro", "conejo", "tortuga")
print(animales[0], animales[-1])
# Resultado: perro tortuga

# 2. Mostrar el tercer color (su índice es 2).
colores = ("ámbar", "coral", "índigo", "lima")
print("Tercer color:", colores[2])
# Resultado: Tercer color: índigo

# Ejercicios propuestos
# 1. Estaciones. Objetivo: practicar índice positivo. Requisito: muestra la
#    segunda estación de ('primavera','verano','otoño','invierno').
#    Esperado: verano.
# 2. Equipo. Objetivo: usar índices negativos. Requisito: muestra el último y
#    penúltimo jugador de ('Ana','Luis','Mara','Paz'). Esperado: Paz Mara.
# 3. Menú seguro. Objetivo: evitar índices inexistentes. Requisito: pide una
#    posición y valida que esté entre 0 y 2 antes de mostrarla.
#    Ejemplo con 9: Esa posición no existe.
#
# Reto: con una tupla de cinco precios, muestra el primero, el del centro y el
# último; antes de acceder, explica qué índices son válidos.
