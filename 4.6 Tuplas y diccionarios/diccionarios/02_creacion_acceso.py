# Unidad 4.6 - Diccionarios: creación y acceso
# Objetivo: crear diccionarios y consultar valores con [] y get().
# Se escribe cada par como clave: valor. Con diccionario[clave], una clave
# inexistente genera KeyError. get(clave) devuelve None si no existe o un valor
# alternativo si se indica: diccionario.get(clave, alternativa).
# Usa [] cuando la clave debe existir; get() cuando puede faltar.

# Ejemplo 1: crear y leer.
libro = {"titulo": "El río", "paginas": 120}
print(libro["titulo"])

# Ejemplo 2: get con una clave presente.
print("Páginas:", libro.get("paginas"))

# Ejemplo 3: clave opcional con resultado alternativo.
print("Autor:", libro.get("autor", "No registrado"))

# Ejemplo 4: consultar de forma segura una selección.
precios = {"pan": 2, "jugo": 3}
producto = "leche"
precio = precios.get(producto)
if precio is None:
    print("Producto no disponible:", producto)
else:
    print("Precio:", precio)
# precios["leche"] habría detenido el programa con KeyError.

# Ejercicios resueltos
# 1. Leer el teléfono si existe; si falta, mostrar aviso.
contacto = {"nombre": "Eva", "telefono": "555-0101"}
print(contacto.get("telefono", "Sin teléfono"))
# Resultado esperado: 555-0101

# 2. Buscar una talla opcional.
tallas = {"camisa": "M"}
print(tallas.get("pantalón", "Talla no registrada"))
# Resultado esperado: Talla no registrada

# Ejercicios propuestos
# 1. Crear una ficha con nombre y grupo; muestra ambos mediante [].
#    Ejemplo: grupo: A.
# 2. Buscar un precio opcional con get(). Si falta, muestra "No disponible".
#    Ejemplo: Precio: No disponible.
# 3. Compara [] y get() para una clave ausente. Usa get() para que el programa
#    continúe e indica qué error evitarías con []. 
#
# Reto: crea un menú de tres productos. Pide un nombre y muestra el precio si
# existe; de lo contrario, informa que no está en el menú.
