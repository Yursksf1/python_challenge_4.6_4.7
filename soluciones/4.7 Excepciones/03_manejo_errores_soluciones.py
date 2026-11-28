# Soluciones - Unidad 4.7, manejo de errores

try:
    edad = int("quince")
except ValueError:
    print("Escribe la edad usando dígitos, por ejemplo 15.")

precios = {"arroz": 4.5, "fruta": 2.0}
producto = "leche"
precio = precios.get(producto)
if precio is None:
    print("Producto no encontrado. Revisa el nombre e inténtalo otra vez.")
else:
    print("Precio:", precio)

lugares = ("parque", "museo")
indice = 3
if 0 <= indice < len(lugares):
    print(lugares[indice])
else:
    print("Elige 0 o 1.")

# Reto: búsqueda segura y orientación para el usuario.
catalogo = {"té": 2.0, "café": 3.5, "pan": 1.5}
busqueda = "leche"
valor = catalogo.get(busqueda)
if valor is None:
    print("No encontramos ese producto. Prueba té, café o pan.")
else:
    print("Precio:", valor)
