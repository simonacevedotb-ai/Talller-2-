# Taller 2 - Fundamentos de Python

Repositorio con la solucion completa del **Taller 2** de programacion en Python. Contiene 25 ejercicios organizados en 5 secciones tematicas y un mini-taller integrador final (Seccion 6).

**Autor:** Simon Acevedo

---

## Estructura del Repositorio

```
.
├── Taller 2/
│   ├── seccion1/          # Manejo de Variables y Entrada de Datos
│   │   ├── ejercicio 1.1.py   # Registro de usuario
│   │   ├── ejercicio 1.2.py   # Calculadora basica
│   │   ├── ejercicio 1.3.py   # Validacion de correo electronico
│   │   ├── ejercicio 1.4.py   # Validador de contrasena segura
│   │   └── ejercicio 1.5.py   # Convertidor de unidades con menu
│   ├── seccion2/          # Implementacion de Condicionales
│   │   ├── ejercicio 2.1.py   # Clasificacion de edades
│   │   ├── ejercicio 2.2.py   # Menu de opciones basico
│   │   ├── ejercicio 2.3.py   # Calculadora con menu mejorado
│   │   ├── ejercicio 2.4.py   # Sistema de calificaciones con letras
│   │   └── ejercicio 2.5.py   # Simulador de descuentos por categoria
│   ├── seccion3/          # Uso de Ciclos for y while
│   │   ├── ejercicio 3.1.py   # Generador de numeros pares
│   │   ├── ejercicio 3.2.py   # Acumulador numerico
│   │   ├── ejercicio 3.3.py   # Busqueda en lista de nombres
│   │   ├── ejercicio 3.4.py   # Tabla de multiplicar interactiva
│   │   └── ejercicio 3.5.py   # Eliminador de duplicados en lista
│   ├── seccion4/          # Gestion de Listas y Diccionarios
│   │   ├── ejercicio 4.1.py   # Lista de compras
│   │   ├── ejercicio 4.2.py   # Directorio de contactos
│   │   ├── ejercicio 4.3.py   # Gestor de inventario
│   │   ├── ejercicio 4.4.py   # Analizador estadistico
│   │   └── ejercicio 4.5.py   # Comparador avanzado de listas
│   └── seccion5/          # Creacion y Uso de Funciones
│       ├── ejercicio 5.1.py   # Generador de saludos personalizados
│       ├── ejercicio 5.2.py   # Calculadora de promedios
│       ├── ejercicio 5.3.py   # Calculadora con funciones separadas
│       ├── ejercicio 5.4.py   # Detector de palindromos
│       └── ejercicio 5.5.py   # Factorial recursivo
├── seccion6/
│   └── sistema biblioteca.py  # Mini-Taller Integrador: Sistema de Biblioteca
└── requirements.txt
```

---

## Secciones

### Seccion 1 - Manejo de Variables y Entrada de Datos

Ejercicios enfocados en la captura de datos del usuario mediante `input()`, uso de variables, formateo de cadenas con f-strings y validaciones basicas de entrada.

| Ejercicio | Descripcion |
|-----------|-------------|
| 1.1 | Registro de usuario con validacion de edad positiva |
| 1.2 | Calculadora basica (+, -, *, /) con validacion de division por cero |
| 1.3 | Validacion de correo electronico (verifica `@` y `.`) |
| 1.4 | Validador de contrasena segura (longitud, mayusculas, numeros, caracteres especiales) |
| 1.5 | Convertidor de unidades: Celsius/Fahrenheit, Km/Millas, Kg/Libras |

### Seccion 2 - Implementacion de Condicionales

Ejercicios que aplican estructuras de control `if`, `elif` y `else` para tomar decisiones logicas dentro del programa.

| Ejercicio | Descripcion |
|-----------|-------------|
| 2.1 | Clasificacion por rango de edad (nino, adolescente, adulto, adulto mayor) |
| 2.2 | Menu interactivo basico con 3 opciones |
| 2.3 | Calculadora con menu mejorado y ciclo `while` para multiples operaciones |
| 2.4 | Conversion de nota numerica (0-100) a calificacion con letras (A-F) |
| 2.5 | Simulador de descuentos por categoria de cliente (A: 20%, B: 15%, C: 10%) |

### Seccion 3 - Uso de Ciclos `for` y `while`

Ejercicios que practican la repeticion de instrucciones mediante bucles, control de flujo con `break` y acumuladores.

| Ejercicio | Descripcion |
|-----------|-------------|
| 3.1 | Generador de numeros pares del 1 a N usando `for` |
| 3.2 | Acumulador que suma numeros hasta que el usuario ingresa 0 |
| 3.3 | Busqueda lineal de un nombre en una lista predefinida |
| 3.4 | Generador interactivo de tablas de multiplicar (del 1 al 10) |
| 3.5 | Eliminador de duplicados usando lista auxiliar (sin `set()`) |

### Seccion 4 - Gestion de Listas y Diccionarios

Ejercicios que trabajan con estructuras de datos como listas y diccionarios para almacenar, buscar, modificar y comparar informacion.

| Ejercicio | Descripcion |
|-----------|-------------|
| 4.1 | Lista de compras: agregar, eliminar y mostrar productos |
| 4.2 | Directorio de contactos con diccionario (nombre -> telefono) |
| 4.3 | Gestor de inventario con lista de diccionarios y actualizacion de precios |
| 4.4 | Analizador estadistico: maximo, minimo, promedio y suma de una lista |
| 4.5 | Comparador de dos listas: elementos comunes y unicos (sin conjuntos) |

### Seccion 5 - Creacion y Uso de Funciones

Ejercicios que introducen la modularizacion del codigo mediante funciones definidas por el usuario, parametros, retorno de valores y recursividad.

| Ejercicio | Descripcion |
|-----------|-------------|
| 5.1 | Funcion `saludar(nombre, hora)` con saludo segun franja horaria |
| 5.2 | Funcion `calcular_promedio(lista)` con validacion de lista vacia |
| 5.3 | Calculadora refactorizada con funciones separadas por operacion |
| 5.4 | Funcion `es_palindromo(texto)` que ignora espacios y puntuacion |
| 5.5 | Funcion recursiva `factorial(n)` con validacion de negativos |

### Seccion 6 - Mini-Taller Integrador: Sistema de Gestion de Biblioteca

Proyecto final que integra todos los conceptos anteriores en un sistema completo de gestion de biblioteca. Incluye:

- **Estructura de datos:** Lista de diccionarios con campos `id`, `titulo`, `autor`, `anio` y `disponible`.
- **Funciones principales:** Agregar, mostrar, buscar, prestar, devolver y eliminar libros.
- **Funciones adicionales:** Filtrar libros por autor, ver estadisticas del sistema y exportar el catalogo a archivo `.txt`.
- **Menu interactivo** con ciclo `while` y validacion de entradas.

---

## Requisitos

- Python 3.x

No se requieren dependencias externas. Todos los ejercicios utilizan exclusivamente la biblioteca estandar de Python.

---

## Como Ejecutar

Cada ejercicio es un script independiente que se ejecuta desde la terminal:

```bash
# Ejemplo: ejecutar el ejercicio 1.1
python "Taller 2/seccion1/ejercicio 1.1.py"

# Ejemplo: ejecutar el sistema de biblioteca
python "seccion6/sistema biblioteca.py"
```

---

## Conceptos Cubiertos

- Variables y tipos de datos
- Entrada/salida con `input()` y `print()`
- Condicionales (`if` / `elif` / `else`)
- Ciclos (`for` y `while`)
- Listas y diccionarios
- Funciones (parametros, retorno, recursividad)
- Validacion de datos
- Manejo de archivos (escritura a `.txt`)
- Comprension de listas
