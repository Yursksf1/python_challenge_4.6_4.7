# Soluciones - Unidad 4.6, tuplas: índices

estaciones = ("primavera", "verano", "otoño", "invierno")
print(estaciones[1])

equipo = ("Ana", "Luis", "Mara", "Paz")
print(equipo[-1], equipo[-2])

opciones = ("té", "agua", "jugo")
posicion = int(input("Elige una posición (0 a 2): "))
if posicion >= 0 and posicion < len(opciones):
    print(opciones[posicion])
else:
    print("Esa posición no existe.")

precios = (2.5, 4.0, 3.25, 8.0, 6.5)
print("Índices válidos: 0 a 4")
print(precios[0], precios[2], precios[-1])
