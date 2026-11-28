# Soluciones - Unidad 4.6, diccionarios: recorridos

asignaturas = {"ciencias": 1, "arte": 2, "inglés": 3}
for asignatura in asignaturas:
    print(asignatura)

edades = {"Ari": 12, "Noa": 14, "Sol": 13}
suma_edades = 0
for edad in edades.values():
    suma_edades = suma_edades + edad
print("Suma:", suma_edades)

stock = {"tinta": 0, "papel": 4, "clips": 0}
for producto, cantidad in stock.items():
    if cantidad == 0:
        print(producto, "sin existencias")

calificaciones = {"Mara": 8, "Luis": 6, "Eva": 10}
suma_notas = 0
for estudiante, nota in calificaciones.items():
    print(estudiante, "obtuvo", nota)
    suma_notas = suma_notas + nota
    if nota >= 7:
        print(estudiante, "aprobó")
print("Suma de notas:", suma_notas)
