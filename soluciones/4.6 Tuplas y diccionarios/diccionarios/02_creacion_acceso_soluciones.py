# Soluciones - Unidad 4.6, diccionarios: creación y acceso

estudiante = {"nombre": "Noa", "grupo": "A"}
print("Nombre:", estudiante["nombre"], "| Grupo:", estudiante["grupo"])

precios = {"pan": 2.0, "jugo": 3.25}
print("Precio:", precios.get("queso", "No disponible"))

colores = {"azul": "frío"}
print(colores.get("rojo", "No registrado"))
print("Con corchetes una clave ausente produce KeyError.")

menu = {"sopa": 4.0, "arroz": 2.5, "ensalada": 3.0}
pedido = input("Producto: ")
precio = menu.get(pedido)
if precio is None:
    print("Ese producto no está en el menú.")
else:
    print("Precio:", precio)
