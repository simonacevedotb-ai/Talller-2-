# ============================================================
# SISTEMA DE GESTIÓN DE BIBLIOTECA
# Mini-Taller Integrador - Sección 6
# ============================================================

# Lista global que almacena todos los libros como diccionarios
biblioteca = []

# Contador global para asignar IDs autoincrementales
contador_id = 1


# ============================================================
# FUNCIÓN: agregar_libro
# Registra un nuevo libro validando los datos ingresados
# ============================================================
def agregar_libro():
    global contador_id  # Usamos la variable global del contador

    print("\n AGREGAR NUEVO LIBRO")
    print("-" * 30)

    # Solicitar y validar el título (no puede estar vacío)
    titulo = input("Título del libro: ").strip()
    if not titulo:
        print(" Error: El título no puede estar vacío.")
        return

    # Solicitar y validar el autor (no puede estar vacío)
    autor = input("Autor del libro: ").strip()
    if not autor:
        print(" Error: El autor no puede estar vacío.")
        return

    # Validar que el año sea numérico y mayor a 1900
    while True:
        anio_str = input("Año de publicación: ").strip()
        if anio_str.isdigit():               # Verifica que solo contenga dígitos
            anio = int(anio_str)
            if anio > 1900:                  # Validación del rango mínimo
                break
            else:
                print(" Error: El año debe ser mayor a 1900.")
        else:
            print(" Error: El año debe ser un número entero.")

    # Crear el diccionario del nuevo libro
    nuevo_libro = {
        "id": contador_id,          # ID autoincremental
        "titulo": titulo,
        "autor": autor,
        "anio": anio,
        "disponible": True          # Por defecto, el libro está disponible
    }

    # Agregar el libro a la lista y actualizar el contador
    biblioteca.append(nuevo_libro)
    contador_id += 1

    print(f" Libro '{titulo}' agregado exitosamente con ID {nuevo_libro['id']}.")


# ============================================================
# FUNCIÓN: mostrar_libros
# Muestra todos los libros del catálogo en formato legible
# ============================================================
def mostrar_libros():
    print("\n CATÁLOGO DE LIBROS")
    print("-" * 50)

    # Verificar si la biblioteca tiene libros
    if not biblioteca:
        print("  No hay libros registrados en el catálogo.")
        return

    # Recorrer cada libro y mostrarlo con el formato solicitado
    for libro in biblioteca:
        estado = "Disponible" if libro["disponible"] else "Prestado"
        print(f"ID: {libro['id']} - '{libro['titulo']}' "
                f"({libro['autor']}, {libro['anio']}) [{estado}]")

    print(f"\nTotal de libros: {len(biblioteca)}")


# ============================================================
# FUNCIÓN: buscar_libro
# Busca libros por título o autor con coincidencias parciales
# ============================================================
def buscar_libro():
    print("\n BUSCAR LIBRO")
    print("-" * 30)

    termino = input("Ingrese título o autor a buscar: ").strip().lower()

    if not termino:
        print(" Error: Debe ingresar un término de búsqueda.")
        return

    # Filtrar libros que contengan el término en título o autor (sin importar mayúsculas)
    resultados = [
        libro for libro in biblioteca
        if termino in libro["titulo"].lower() or termino in libro["autor"].lower()
    ]

    if resultados:
        print(f"\n Se encontraron {len(resultados)} resultado(s):")
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"  ID: {libro['id']} - '{libro['titulo']}' "
                    f"({libro['autor']}, {libro['anio']}) [{estado}]")
    else:
        print(f" No se encontraron libros con el término '{termino}'.")


# ============================================================
# FUNCIÓN: prestar_libro
# Cambia el estado de disponibilidad a False (prestado)
# ============================================================
def prestar_libro(id_libro):
    # Buscar el libro por su ID usando next() con valor por defecto None
    libro = next((l for l in biblioteca if l["id"] == id_libro), None)

    if libro is None:
        print(f" No existe un libro con ID {id_libro}.")
        return

    if not libro["disponible"]:
        print(f" El libro '{libro['titulo']}' ya está prestado.")
        return

    # Cambiar el estado a no disponible (prestado)
    libro["disponible"] = False
    print(f" El libro '{libro['titulo']}' ha sido prestado exitosamente.")


# ============================================================
# FUNCIÓN: devolver_libro
# Cambia el estado de disponibilidad a True (disponible)
# ============================================================
def devolver_libro(id_libro):
    # Buscar el libro por su ID
    libro = next((l for l in biblioteca if l["id"] == id_libro), None)

    if libro is None:
        print(f" No existe un libro con ID {id_libro}.")
        return

    if libro["disponible"]:
        print(f" El libro '{libro['titulo']}' ya está disponible, no fue prestado.")
        return

    # Cambiar el estado a disponible (devuelto)
    libro["disponible"] = True
    print(f" El libro '{libro['titulo']}' ha sido devuelto exitosamente.")


# ============================================================
# FUNCIÓN: eliminar_libro
# Elimina un libro del catálogo solo si no está prestado
# ============================================================
def eliminar_libro(id_libro):
    # Buscar el libro por su ID
    libro = next((l for l in biblioteca if l["id"] == id_libro), None)

    if libro is None:
        print(f" No existe un libro con ID {id_libro}.")
        return

    # No se puede eliminar un libro que está actualmente prestado
    if not libro["disponible"]:
        print(f" No se puede eliminar '{libro['titulo']}' porque está prestado actualmente.")
        return

    # Confirmar antes de eliminar
    confirmacion = input(f"¿Seguro que desea eliminar '{libro['titulo']}'? (s/n): ").strip().lower()
    if confirmacion == "s":
        biblioteca.remove(libro)
        print(f" El libro '{libro['titulo']}' ha sido eliminado del catálogo.")
    else:
        print("  Eliminación cancelada.")


# ============================================================
# FUNCIÓN ADICIONAL: libros_por_autor
# Lista todos los libros de un autor específico
# ============================================================
def libros_por_autor(autor):
    print(f"\n LIBROS DEL AUTOR: {autor}")
    print("-" * 40)

    # Filtrar libros cuyo autor coincida (sin distinguir mayúsculas)
    resultados = [l for l in biblioteca if autor.lower() in l["autor"].lower()]

    if resultados:
        for libro in resultados:
            estado = "Disponible" if libro["disponible"] else "Prestado"
            print(f"  ID: {libro['id']} - '{libro['titulo']}' ({libro['anio']}) [{estado}]")
        print(f"\nTotal de libros de este autor: {len(resultados)}")
    else:
        print(f" No se encontraron libros del autor '{autor}'.")


# ============================================================
# FUNCIÓN ADICIONAL: estadisticas
# Muestra estadísticas generales del catálogo
# ============================================================
def estadisticas():
    print("\n ESTADÍSTICAS DEL SISTEMA")
    print("-" * 35)

    total = len(biblioteca)

    if total == 0:
        print("  No hay libros registrados.")
        return

    # Contar libros disponibles y prestados usando comprensión de listas
    disponibles = sum(1 for l in biblioteca if l["disponible"])
    prestados = total - disponibles

    print(f"  Total de libros registrados : {total}")
    print(f"  Libros disponibles          : {disponibles}")
    print(f"   Libros prestados            : {prestados}")

    # Calcular porcentaje de disponibilidad
    porcentaje = (disponibles / total) * 100
    print(f"   Porcentaje disponible       : {porcentaje:.1f}%")


# ============================================================
# FUNCIÓN ADICIONAL: exportar_a_txt
# Guarda todos los libros en un archivo "biblioteca.txt"
# ============================================================
def exportar_a_txt():
    print("\n EXPORTAR CATÁLOGO A ARCHIVO TXT")
    print("-" * 40)

    if not biblioteca:
        print("  No hay libros para exportar.")
        return

    nombre_archivo = "biblioteca.txt"

    try:
        # Abrir el archivo en modo escritura con codificación UTF-8
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write("=" * 60 + "\n")
            archivo.write("        CATÁLOGO DE LA BIBLIOTECA\n")
            archivo.write("=" * 60 + "\n\n")

            # Escribir cada libro en el archivo
            for libro in biblioteca:
                estado = "Disponible" if libro["disponible"] else "Prestado"
                linea = (f"ID: {libro['id']} - '{libro['titulo']}' "
                            f"({libro['autor']}, {libro['anio']}) [{estado}]\n")
                archivo.write(linea)

            archivo.write("\n" + "-" * 60 + "\n")
            archivo.write(f"Total de libros: {len(biblioteca)}\n")

        print(f" Catálogo exportado exitosamente a '{nombre_archivo}'.")

    except IOError as e:
        print(f" Error al exportar el archivo: {e}")


# ============================================================
# FUNCIÓN AUXILIAR: solicitar_id
# Solicita y valida que el ID ingresado sea un número entero
# ============================================================
def solicitar_id(mensaje):
    while True:
        entrada = input(mensaje).strip()
        if entrada.isdigit() and int(entrada) > 0:
            return int(entrada)
        else:
            print(" Por favor ingrese un número de ID válido (entero positivo).")


# ============================================================
# FUNCIÓN: menu_principal
# Implementa el menú interactivo del sistema
# ============================================================
def menu_principal():
    # Cargar algunos libros de ejemplo para demostración
    datos_ejemplo = [
        {"id": 1, "titulo": "Cien años de soledad", "autor": "Gabriel García Márquez", "anio": 1967, "disponible": True},
        {"id": 2, "titulo": "Don Quijote de la Mancha", "autor": "Miguel de Cervantes", "anio": 1605, "disponible": True},
        {"id": 3, "titulo": "El amor en los tiempos del cólera", "autor": "Gabriel García Márquez", "anio": 1985, "disponible": False},
    ]
    global contador_id
    biblioteca.extend(datos_ejemplo)
    contador_id = 4  # El siguiente ID disponible después de los ejemplos

    # Ciclo principal del menú usando while True
    while True:
        print("\n" + "=" * 50)
        print("       SISTEMA DE GESTIÓN DE BIBLIOTECA")
        print("=" * 50)
        print("  1. Agregar libro")
        print("  2. Mostrar todos los libros")
        print("  3. Buscar libro (por título o autor)")
        print("  4. Prestar libro")
        print("  5. Devolver libro")
        print("  6. Eliminar libro")
        print("  7. Libros por autor")
        print("  8. Estadísticas del sistema")
        print("  9. Exportar catálogo a archivo TXT")
        print("  0. Salir del sistema")
        print("-" * 50)

        opcion = input("Seleccione una opción: ").strip()

        # Evaluar la opción seleccionada por el usuario
        if opcion == "1":
            agregar_libro()

        elif opcion == "2":
            mostrar_libros()

        elif opcion == "3":
            buscar_libro()

        elif opcion == "4":
            mostrar_libros()
            id_libro = solicitar_id("Ingrese el ID del libro a prestar: ")
            prestar_libro(id_libro)

        elif opcion == "5":
            mostrar_libros()
            id_libro = solicitar_id("Ingrese el ID del libro a devolver: ")
            devolver_libro(id_libro)

        elif opcion == "6":
            mostrar_libros()
            id_libro = solicitar_id("Ingrese el ID del libro a eliminar: ")
            eliminar_libro(id_libro)

        elif opcion == "7":
            autor = input("\nIngrese el nombre del autor: ").strip()
            if autor:
                libros_por_autor(autor)
            else:
                print(" Debe ingresar un nombre de autor.")

        elif opcion == "8":
            estadisticas()

        elif opcion == "9":
            exportar_a_txt()

        elif opcion == "0":
            print("\n ¡Hasta luego! Gracias por usar el Sistema de Biblioteca.")
            break  # Salir del ciclo while y terminar el programa

        else:
            print("  Opción no válida. Por favor seleccione una opción del menú.")

        # Pausa para que el usuario lea los resultados antes de volver al menú
        input("\nPresione Enter para continuar...")


# ============================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# Se ejecuta solo cuando el script corre directamente
# ============================================================
if __name__ == "__main__":
    menu_principal()