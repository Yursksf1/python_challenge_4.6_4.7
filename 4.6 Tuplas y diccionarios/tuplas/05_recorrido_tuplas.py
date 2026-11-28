# Unidad 4.6 - Tuplas: recorrido
# Objetivo: procesar todos los elementos con for y con índices.
# Un recorrido visita cada elemento en orden. for elemento in tupla es directo;
# range(len(tupla)) permite obtener el índice. La tupla no se modifica durante
# el recorrido. Se combina con if para seleccionar valores.

# Ejemplo 1: recorrido directo.
animales = ("gato", "perro", "pez")
for animal in animales:
    print("Animal:", animal)

# Ejemplo 2: recorrido con índices.
productos = ("jabón", "arroz", "té")
for indice in range(len(productos)):
    print(indice, productos[indice])

# Ejemplo 3: seleccionar calificaciones aprobatorias.
notas = (5, 8, 6, 10)
for nota in notas:
    if nota >= 7:
        print("Aprobada:", nota)

# Ejemplo 4: contar productos costosos.
precios = (12, 35, 18, 50)
cantidad = 0
for precio in precios:
    if precio >= 30:
        cantidad = cantidad + 1
print("Precios de 30 o más:", cantidad)

# Ejercicios resueltos
# 1. Imprimir cada día.
dias = ("lunes", "miércoles", "viernes")
for dia in dias:
    print(dia)
# Resultado: se muestran los tres días, uno por línea.

# 2. Contar temperaturas mayores que 20.
temperaturas = (18, 22, 21, 19)
conteo = 0
for temperatura in temperaturas:
    if temperatura > 20:
        conteo = conteo + 1
print("Mayores que 20:", conteo)
# Resultado esperado: Mayores que 20: 2

# Ejercicios propuestos
# 1. Lista de compras. Objetivo: recorrido directo. Requisito: imprime cada
#    elemento de ('pan','fruta','agua'). Ejemplo: un producto por línea.
# 2. Números pares. Objetivo: combinar for e if. Requisito: muestra pares de
#    (3,4,7,10). Esperado: 4 y 10.
# 3. Promedio. Objetivo: acumular valores. Requisito: calcula promedio de tres
#    calificaciones. Ejemplo para (6,8,10): 8.0.
#
# Reto: recorre una tupla de cinco ventas, muestra cada venta y cuenta cuántas
# alcanzan la meta de 100. Informa el conteo final.
