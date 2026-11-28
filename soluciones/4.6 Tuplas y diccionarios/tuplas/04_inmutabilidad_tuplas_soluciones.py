# Soluciones - Unidad 4.6, tuplas: inmutabilidad

ubicacion = (3, 7)
print("Ubicación:", ubicacion)

notas = [9, 7, 8]
notas[0] = 9
print(notas)

print("La asignación a una posición de tupla produce TypeError.")

salon = (8, 6)
area = salon[0] * salon[1]
print("Área del salón:", area, "metros cuadrados")
print("La tupla representa dimensiones que este ejemplo no modifica.")
