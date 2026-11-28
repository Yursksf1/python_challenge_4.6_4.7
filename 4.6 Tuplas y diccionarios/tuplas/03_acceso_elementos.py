# Unidad 4.6 - Tuplas: acceso a elementos
# Objetivo: consultar elementos individuales usando índices.
# Los índices son posiciones numéricas y empiezan en cero; se escriben
# entre corchetes después del nombre de la tupla. len() indica cuántos hay.
# Consultar no modifica la tupla. Un índice inexistente genera IndexError;
# valida el rango cuando el dato se elige durante la ejecución.

# Ejemplo 1: acceder por posición.
precios = (1.25, 2.50, 3.75)
print("Precio inicial:", precios[0])

# Ejemplo 2: acceder a datos de un registro fijo.
alumna = ("Sofía", 14, 9.2)
print("Nombre:", alumna[0], "Edad:", alumna[1])

# Ejemplo 3: usar una posición ingresada por el usuario.
dias = ("lunes", "martes", "miércoles")
eleccion = 1
if 0 <= eleccion < len(dias):
    print("Elegiste:", dias[eleccion])
else:
    print("La posición no está disponible.")

# Ejemplo 4: longitud y último elemento.
print("Cantidad:", len(dias), "| Último:", dias[len(dias) - 1])

# Ejercicios resueltos
# 1. Consultar el nombre de la tienda.
tienda = ("La Esquina", "Centro", 8)
print("Tienda:", tienda[0])
# Resultado esperado: Tienda: La Esquina

# 2. Mostrar un mensaje si el índice es válido.
notas = (6, 8, 10)
indice = 3
if 0 <= indice < len(notas):
    print(notas[indice])
else:
    print("No hay una nota en esa posición.")
# Resultado esperado: No hay una nota en esa posición.

# Ejercicios propuestos
# 1. Libro. Objetivo: acceder a un campo. Requisito: crea (título, autor, año)
#    y muestra el autor. Ejemplo: Autor: Isabel.
# 2. Temperaturas. Objetivo: usar len(). Requisito: muestra primera y última
#    lectura. Ejemplo para (18,20,21): 18 y 21.
# 3. Consulta segura. Objetivo: validar un índice recibido con input().
#    Requisito: informa si es válido antes de mostrar el elemento.
#
# Reto: crea una tupla con cuatro ciudades y permite elegir una posición.
# Muestra la ciudad o un mensaje claro si la posición no existe.
