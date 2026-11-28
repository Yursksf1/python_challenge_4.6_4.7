# Soluciones - Unidad 4.6, diccionarios: agregar y eliminar

perfil = {"nombre": "Ivo"}
perfil["ciudad"] = "Lima"
print(perfil)

materias = {"matemáticas": 8, "historia": 9}
if "historia" in materias:
    del materias["historia"]
print(materias)

almacen = {"cajas": 4, "bolsas": 6}
retirado = almacen.pop("cajas")
print("Retirado:", retirado)

tareas = {"leer": "pendiente", "ordenar": "completada"}
tareas["estudiar"] = "pendiente"
if "ordenar" in tareas:
    del tareas["ordenar"]
print("Tareas:", tareas)
