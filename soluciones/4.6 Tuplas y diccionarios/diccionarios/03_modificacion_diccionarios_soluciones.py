# Soluciones - Unidad 4.6, diccionarios: modificación

fruta = {"nombre": "pera", "precio": 1.2}
fruta["precio"] = 1.5
print(fruta)

persona = {"nombre": "Ari", "edad": 15}
persona["edad"] = 16
print("Edad:", persona["edad"])

stock = {"cajas": 9}
stock["cajas"] = stock["cajas"] - 2
print("Quedan:", stock["cajas"])

puntajes = {"equipo_rojo": 10, "equipo_azul": 8}
ganador = "equipo_azul"
puntajes[ganador] = puntajes[ganador] + 5
print("Puntajes:", puntajes)
