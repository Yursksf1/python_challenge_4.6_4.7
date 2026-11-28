# Unidad 4.6 - Diccionarios: recorridos
# Objetivo: recorrer claves, valores o pares y elegir datos con condicionales.
# for clave in diccionario recorre las claves; keys() las hace explícitas;
# values() recorre los valores; items() entrega ambos. Elige el recorrido
# según qué dato necesites. Las claves no se buscan con un índice numérico.

# Ejemplo 1: recorrido directo de claves.
salon = {"pizarrón": 1, "sillas": 20}
for elemento in salon:
    print("Elemento:", elemento)

# Ejemplo 2: recorrer valores para acumular.
ventas = {"lunes": 30, "martes": 45, "miércoles": 25}
total = 0
for venta in ventas.values():
    total = total + venta
print("Total:", total)

# Ejemplo 3: recorrer pares y filtrar.
calificaciones = {"Alma": 9, "Beto": 6, "Ciro": 8}
for estudiante, nota in calificaciones.items():
    if nota >= 7:
        print(estudiante, "aprobó")

# Ejemplo 4: buscar una clave y mostrar todos los pares.
for producto, unidades in {"arroz": 4, "frijol": 2}.items():
    print(producto, ":", unidades)

# Ejercicios resueltos
# 1. Mostrar productos con existencias bajas.
stock = {"lápices": 3, "hojas": 20}
for producto, cantidad in stock.items():
    if cantidad < 5:
        print(producto, "requiere reposición")
# Resultado: lápices requiere reposición

# 2. Sumar puntuaciones de juegos.
puntos = {"nivel1": 10, "nivel2": 15}
suma = 0
for valor in puntos.values():
    suma = suma + valor
print("Puntos:", suma)
# Resultado esperado: Puntos: 25

# Ejercicios propuestos
# 1. Recorre claves y muestra los nombres de tres asignaturas.
# 2. Suma las edades guardadas en un diccionario pequeño.
# 3. Recorre pares de producto y stock; muestra los productos con stock cero.
#
# Reto: crea un diccionario de calificaciones. Muestra cada estudiante y nota,
# informa quién aprobó (nota >= 7) y calcula la suma de notas.
