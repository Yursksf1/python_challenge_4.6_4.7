# Soluciones - Unidad 4.6, tuplas: acceso

libro = ("El jardín", "Isabel", 2021)
print("Autor:", libro[1])

lecturas = (18, 20, 21)
print(lecturas[0], "y", lecturas[-1])

colores = ("rojo", "azul", "verde")
indice = int(input("Índice (0 a 2): "))
if 0 <= indice < len(colores):
    print(colores[indice])
else:
    print("Índice no válido.")

ciudades = ("Quito", "Lima", "Bogotá", "Santiago")
posicion = int(input("Elige una ciudad (0 a 3): "))
if 0 <= posicion < len(ciudades):
    print("Ciudad:", ciudades[posicion])
else:
    print("Esa posición no existe.")
