# Python: tuplas, diccionarios y excepciones

Material independiente de apoyo para las unidades **4.6 Tuplas y diccionarios**
y **4.7 Excepciones**. Contiene explicaciones en español, ejemplos ejecutables,
ejercicios resueltos, actividades para practicar y retos integradores.

## Requisitos

- Python 3 instalado.
- Editor recomendado: Visual Studio Code (también sirve cualquier editor de
  texto y una terminal).
- Conocimientos previos: variables, tipos básicos, operadores, condicionales y
  ciclos.

Comprueba la instalación desde una terminal:

```text
python --version
```

En algunas instalaciones de Windows también se puede usar `py --version`; en
Linux/macOS suele estar disponible `python3 --version`.

## Estructura del repositorio

```text
python-tuplas-diccionarios-excepciones/
├── README.md
├── 4.6 Tuplas y diccionarios/
│   ├── tuplas/          # Cinco lecciones y actividades sobre tuplas
│   └── diccionarios/    # Ocho lecciones y actividades sobre diccionarios
├── 4.7 Excepciones/     # Seis lecciones y actividades sobre excepciones
└── soluciones/
    ├── 4.6 Tuplas y diccionarios/
    │   ├── tuplas/      # Respuestas y retos de las cinco lecciones
    │   └── diccionarios/# Respuestas y retos de las ocho lecciones
    └── 4.7 Excepciones/ # Respuestas y retos de las seis lecciones
```

Cada archivo de trabajo es independiente. Los archivos que terminan en
`_soluciones.py` contienen respuestas a los ejercicios propuestos y al reto
del archivo con el mismo número y nombre.

## Unidad 4.6 – Tuplas y diccionarios

Una tupla guarda elementos ordenados que no se modifican; un diccionario
relaciona claves descriptivas con valores. En estas lecciones se practican su
creación, consulta, actualización o recorrido según corresponda.

### Tuplas

| Archivo | Contenido | Objetivo |
|---|---|---|
| [01_creacion_tuplas.py](4.6%20Tuplas%20y%20diccionarios/tuplas/01_creacion_tuplas.py) | Creación, tipos variados, tupla unitaria y comparación con listas | Crear tuplas apropiadas |
| [02_indices_tuplas.py](4.6%20Tuplas%20y%20diccionarios/tuplas/02_indices_tuplas.py) | Índices positivos y negativos | Localizar elementos por posición |
| [03_acceso_elementos.py](4.6%20Tuplas%20y%20diccionarios/tuplas/03_acceso_elementos.py) | Acceso individual y validación de índices | Consultar elementos sin salir del rango |
| [04_inmutabilidad_tuplas.py](4.6%20Tuplas%20y%20diccionarios/tuplas/04_inmutabilidad_tuplas.py) | Inmutabilidad y comparación con listas | Elegir entre una estructura fija o modificable |
| [05_recorrido_tuplas.py](4.6%20Tuplas%20y%20diccionarios/tuplas/05_recorrido_tuplas.py) | Recorrido con `for`, índices y condiciones | Procesar y filtrar los elementos |

### Diccionarios

| Archivo | Contenido | Objetivo |
|---|---|---|
| [01_pares_clave_valor.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/01_pares_clave_valor.py) | Claves, valores y comparación con listas y tuplas | Comprender los pares clave-valor |
| [02_creacion_acceso.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/02_creacion_acceso.py) | Crear, consultar con corchetes y usar `get()` | Acceder a claves obligatorias u opcionales |
| [03_modificacion_diccionarios.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/03_modificacion_diccionarios.py) | Actualización de valores | Modificar datos existentes |
| [04_agregar_eliminar_elementos.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/04_agregar_eliminar_elementos.py) | Agregar pares, `del`, `pop()` y comprobación de claves | Mantener actualizado un registro |
| [05_metodo_keys.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/05_metodo_keys.py) | Método `keys()` y recorrido de claves | Listar y contar claves |
| [06_metodo_values.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/06_metodo_values.py) | Método `values()` y recorrido de valores | Sumar o filtrar valores |
| [07_metodo_items.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/07_metodo_items.py) | Método `items()` y desempaquetamiento | Procesar claves y valores juntos |
| [08_recorrido_diccionarios.py](4.6%20Tuplas%20y%20diccionarios/diccionarios/08_recorrido_diccionarios.py) | Recorridos de claves, valores y pares con condiciones | Elegir y combinar recorridos |

## Unidad 4.7 – Excepciones

Las excepciones son situaciones que Python detecta durante la ejecución, como
una conversión inválida o una división entre cero. Aprender a manejarlas ayuda
a explicar el problema y a evitar que un caso previsto interrumpa el programa.

| Archivo | Contenido | Objetivo |
|---|---|---|
| [01_que_son_excepciones.py](4.7%20Excepciones/01_que_son_excepciones.py) | Concepto, error de sintaxis y excepción | Diferenciar fallos de escritura y de ejecución |
| [02_errores_ejecucion.py](4.7%20Excepciones/02_errores_ejecucion.py) | División, conversión, índice y clave | Reconocer errores habituales |
| [03_manejo_errores.py](4.7%20Excepciones/03_manejo_errores.py) | Validaciones y mensajes útiles | Controlar situaciones previstas |
| [04_try_except.py](4.7%20Excepciones/04_try_except.py) | `try`, `except` específico y casos múltiples | Capturar distintos tipos de excepción |
| [05_else_finally.py](4.7%20Excepciones/05_else_finally.py) | Ejecución de `else` y `finally` | Distinguir éxito del cierre garantizado |
| [06_tipos_excepciones.py](4.7%20Excepciones/06_tipos_excepciones.py) | `ValueError`, `TypeError`, `ZeroDivisionError`, `IndexError`, `KeyError`, `NameError` y `FileNotFoundError` | Identificar causas comunes sin memorizar todas las excepciones |

## Soluciones

Intenta primero resolver las actividades sin consultar las respuestas. Cada
archivo de soluciones corresponde al archivo de trabajo con el mismo número:

- [Soluciones de tuplas](soluciones/4.6%20Tuplas%20y%20diccionarios/tuplas/)
- [Soluciones de diccionarios](soluciones/4.6%20Tuplas%20y%20diccionarios/diccionarios/)
- [Soluciones de excepciones](soluciones/4.7%20Excepciones/)

## Cómo ejecutar los ejemplos

1. Descarga o clona este repositorio y abre una terminal en su carpeta raíz.
2. Ejecuta el archivo de la lección que quieras estudiar. Las rutas con
   espacios deben ir entre comillas.

Windows:

```powershell
python "4.6 Tuplas y diccionarios/tuplas/01_creacion_tuplas.py"
py "4.7 Excepciones/04_try_except.py"
```

Linux/macOS:

```bash
python3 "4.6 Tuplas y diccionarios/tuplas/01_creacion_tuplas.py"
python3 "4.7 Excepciones/04_try_except.py"
```

Los ejemplos muestran sus datos directamente. Algunos archivos de soluciones
solicitan una posición o un producto por teclado; sigue el mensaje que aparece
en la terminal.

## Metodología de estudio

1. Lee la explicación y el objetivo de la lección.
2. Ejecuta los ejemplos y observa sus resultados.
3. Cambia valores para experimentar y predecir qué ocurrirá.
4. Resuelve los ejercicios propuestos por tu cuenta.
5. Desarrolla el reto integrador.
6. Consulta las soluciones después de intentar las actividades y compara el
   razonamiento, no solo el resultado.

## Recomendaciones finales

- Escribe el código y ejecútalo con frecuencia; los mensajes de Python también
  ayudan a aprender.
- Prueba datos distintos, incluidos límites y casos no disponibles.
- Mantén cada programa pequeño mientras estás aprendiendo.
- En excepciones, captura únicamente los casos que sabes manejar y comunica
  con claridad qué puede hacer la persona usuaria.
- Puedes proponer nombres y contextos propios para los retos, manteniendo los
  requisitos de cada actividad.
