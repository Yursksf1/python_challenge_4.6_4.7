# Soluciones - Unidad 4.6, diccionarios: items()

ciudades = {"Lima": "Perú", "Quito": "Ecuador"}
for ciudad, pais in ciudades.items():
    print(ciudad, "está en", pais)

tienda = {"pan": 2.5, "queso": 6}
for producto, precio in tienda.items():
    if precio < 5:
        print(producto, "cuesta", precio, "(menor a 5)")
    else:
        print(producto, "cuesta", precio)

personas = {"Eva": 17, "Tomás": 20, "Nico": 18}
for nombre, edad in personas.items():
    if edad >= 18:
        print(nombre, "tiene", edad)

alimentos = {"conejo": "zanahoria", "gato": "pescado", "vaca": "pasto"}
for animal, alimento in alimentos.items():
    print("El", animal, "come", alimento)
