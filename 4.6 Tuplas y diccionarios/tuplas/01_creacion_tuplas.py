# Unidad 4.6 - Tuplas: creación
# Objetivo: crear tuplas y distinguirlas de las listas.
# Una tupla agrupa valores en un orden fijo. Se escribe entre paréntesis
# y sus elementos se separan con comas. Sirve para datos que no deben cambiar.
# A diferencia de una lista (que usa corchetes y se puede modificar), la tupla
# es inmutable. Una tupla de un elemento necesita una coma final.

# Ejemplo 1: tupla vacía y tuplas sencillas.
vacia = ()
colores = ("rojo", "verde", "azul")
print("Colores:", colores)

# Ejemplo 2: una tupla admite distintos tipos de datos.
estudiante = ("Lucía", 16, 8.7, True)
print("Registro:", estudiante)

# Ejemplo 3: la coma crea una tupla de un solo elemento.
un_dia = ("lunes",)
no_es_tupla = ("lunes")
print(type(un_dia).__name__, type(no_es_tupla).__name__)

# Ejemplo 4: lista y tupla para comparar.
lista_compra = ["pan", "leche"]
tupla_coordenada = (4, 9)
lista_compra.append("fruta")
print("Lista modificable:", lista_compra, "| Coordenada fija:", tupla_coordenada)

# Ejercicios resueltos
# 1. Guardar los datos básicos de una mascota.
mascota = ("Nube", "gato", 3)
print("Mascota:", mascota)
# Resultado esperado: Mascota: ('Nube', 'gato', 3)

# 2. Crear una tupla con los días de clase y mostrarla.
dias_clase = ("martes", "jueves")
print("Días de clase:", dias_clase)
# Resultado esperado: Días de clase: ('martes', 'jueves')

# Ejercicios propuestos (no están resueltos aquí)
# 1. Inventario de frutas. Objetivo: guardar tres nombres en una tupla.
#    Requisito: imprime la tupla. Ejemplo: ('pera', 'uva', 'kiwi')
# 2. Ficha de película. Objetivo: combinar texto, entero y decimal.
#    Requisito: título, año y duración. Ejemplo: ('Cielo', 2020, 95.5)
# 3. Un solo producto. Objetivo: reconocer la coma de una tupla unitaria.
#    Requisito: crea una tupla con 'cuaderno'. Ejemplo: ('cuaderno',)
#
# Reto: crea un registro fijo de una excursión con nombre, destino y costo.
# Imprime el registro e indica en un comentario por qué elegiste una tupla.
