# Unidad 4.6 - Diccionarios: pares clave-valor
# Objetivo: comprender cómo se relacionan claves con valores.
# Un diccionario guarda pares clave: valor. Las claves permiten buscar datos
# por nombre, mientras listas y tuplas se consultan por índice numérico.
# Las claves son únicas; los valores pueden repetirse. Se usa cuando cada dato
# tiene una etiqueta, como el precio de un producto o la edad de una persona.
# Sintaxis: {"clave": valor}. Un diccionario puede modificarse.

# Ejemplo 1: datos asociados a etiquetas.
producto = {"nombre": "café", "precio": 4.5}
print(producto)

# Ejemplo 2: claves de texto y valores distintos.
estudiante = {"nombre": "Mara", "edad": 15, "activo": True}
print(estudiante["nombre"], estudiante["edad"])

# Ejemplo 3: una lista se consulta por posición, el diccionario por clave.
colores = ["rojo", "azul"]
print("Índice de lista:", colores[0])
print("Clave de diccionario:", producto["nombre"])

# Ejemplo 4: asociar animales y hábitats.
habitats = {"tortuga": "agua", "zorro": "bosque"}
print("El zorro vive en el", habitats["zorro"])

# Ejercicios resueltos
# 1. Crear datos de una tienda.
tienda = {"nombre": "La Plaza", "abierta": True}
print(tienda["nombre"])
# Resultado esperado: La Plaza

# 2. Consultar inventario mediante producto.
inventario = {"lápices": 12, "cuadernos": 5}
print("Cuadernos:", inventario["cuadernos"])
# Resultado esperado: Cuadernos: 5

# Ejercicios propuestos
# 1. Ficha de mascota. Objetivo: relacionar etiquetas y datos. Requisito:
#    guarda nombre, especie y edad. Ejemplo: especie -> "gato".
# 2. Menú. Objetivo: comparar estructuras. Requisito: guarda dos comidas con
#    sus precios y muestra una por clave. Ejemplo: precio de sopa: 3.5.
# 3. Inventario. Objetivo: elegir clave descriptiva. Requisito: relaciona tres
#    productos con cantidades. Ejemplo: {'pan': 8, ...}.
#
# Reto: crea un diccionario para un estudiante con nombre, curso y promedio.
# Imprime una oración que use sus valores y explica qué representa cada clave.
