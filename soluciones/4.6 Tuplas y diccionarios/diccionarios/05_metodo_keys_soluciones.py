# Soluciones - Unidad 4.6, diccionarios: keys()

libros = {"El mar": 120, "La ruta": 90}
for titulo in libros.keys():
    print(titulo)

agenda = {"Ana": "111", "Paz": "222", "Leo": "333"}
cantidad = 0
for nombre in agenda.keys():
    cantidad = cantidad + 1
print("Contactos:", cantidad)

menu = {"agua": 1, "té": 2}
if "agua" in menu.keys():
    print("Agua disponible")
else:
    print("Agua no disponible")

inventario = {"pan": 5, "fruta": 8, "arroz": 4}
cantidad = 0
for producto in inventario.keys():
    print(producto)
    cantidad = cantidad + 1
print("Productos registrados:", cantidad)
