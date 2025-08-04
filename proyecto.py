# Diccionarios para almacenar los datos de la biblioteca
# Cada libro se almacena con un código único como clave y un diccionario con sus detalles como valor.
libros = {}
# Cada usuario se almacena con un ID único como clave y un diccionario con sus detalles como valor.
usuarios = {}
# Los préstamos se almacenan con el código del libro como clave. El valor es un diccionario
# que contiene el ID del usuario que lo tiene prestado y el estado (True si está prestado).
prestamos = {}

# Contadores para generar IDs únicos
siguiente_id_libro = 1
siguiente_id_usuario = 1

def validar_entero(mensaje):
   
    #Valida que la entrada del usuario sea un número entero.
    
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Entrada inválida. Por favor, ingresa un número entero.")

def validar_string_no_vacio(mensaje):
   
    #Valida que la entrada del usuario sea una cadena no vacía.
    
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        else:
            print("La entrada no puede estar vacía. Por favor, ingresa un valor.")

def registrar_libro():
 
    #Permite al usuario registrar un nuevo libro en la biblioteca.
    #Genera un código único para cada libro.
    
    global siguiente_id_libro  #se utiliza dentro de una función para indicar que una variable se refiere a la variable global, 
                                #permitiendo su modificación dentro de la función
    print("\n--- Registrar Libro ---")
    titulo = validar_string_no_vacio("Ingrese el título del libro: ")
    autor = validar_string_no_vacio("Ingrese el autor del libro: ")
    año_publicacion = validar_entero("Ingrese el año de publicación: ")
    categoria = validar_string_no_vacio("Ingrese la categoría del libro: ")

    # Se usa un diccionario para almacenar la información del libro
    libros[siguiente_id_libro] = {
        "titulo": titulo,
        "autor": autor,
        "año_publicacion": año_publicacion,
        "categoria": categoria,
        "disponible": True  # Por defecto, un libro nuevo está disponible
    }
    print(f"Libro '{titulo}' registrado con el código: {siguiente_id_libro}")
    siguiente_id_libro += 1

def registrar_usuario():
    
    #Permite al usuario registrar un nuevo usuario en la biblioteca.
    #Genera un ID único para cada usuario.
    
    global siguiente_id_usuario
    print("\n--- Registrar Usuario ---")
    nombre = validar_string_no_vacio("Ingrese el nombre del usuario: ")
    edad = validar_entero("Ingrese la edad del usuario: ")
    correo = validar_string_no_vacio("Ingrese el correo electrónico del usuario: ")

    # Se usa un diccionario para almacenar la información del usuario
    usuarios[siguiente_id_usuario] = {
        "nombre": nombre,
        "edad": edad,
        "correo": correo
    }
    print(f"Usuario '{nombre}' registrado con el ID: {siguiente_id_usuario}")
    siguiente_id_usuario += 1

def prestar_libro():
   
    #Permite prestar un libro a un usuario.
    #Verifica la disponibilidad del libro y registra el préstamo.
    
    print("\n--- Prestar Libro ---")
    if not libros:                                           #Verifica si el diccionario global libros está vacío. 
        print("No hay libros registrados para prestar.")     #Si no hay libros registrados en el sistema, la condición es verdadera.
        return
    if not usuarios:
        print("No hay usuarios registrados para realizar préstamos.")
        return  #Sale de la función, ya que no se puede realizar un préstamo sin libros.

    # Mostrar libros disponibles
    print("Libros disponibles:")
    libros_disponibles = False
    for codigo, info_libro in libros.items():
        if info_libro["disponible"]:
            print(f"  Código: {codigo}, Título: {info_libro['titulo']}, Autor: {info_libro['autor']}")
            libros_disponibles = True

    if not libros_disponibles:
        print("No hay libros disponibles para prestar en este momento.")
        return

    codigo_libro = validar_entero("Ingrese el código del libro a prestar: ")
    id_usuario = validar_entero("Ingrese el ID del usuario que toma prestado el libro: ")

    if codigo_libro not in libros:
        print("Error: El código del libro no existe.")
    elif id_usuario not in usuarios:
        print("Error: El ID del usuario no existe.")
    elif not libros[codigo_libro]["disponible"]:
        print(f"El libro '{libros[codigo_libro]['titulo']}' no está disponible para préstamo.")
    else:
        # Actualizar el estado del libro
        libros[codigo_libro]["disponible"] = False
        # Registrar el préstamo
        prestamos[codigo_libro] = {"usuario_id": id_usuario}
        print(f"El libro '{libros[codigo_libro]['titulo']}' ha sido prestado a '{usuarios[id_usuario]['nombre']}'.")

def devolver_libro():
    
    #Permite devolver un libro prestado.
    #Actualiza el estado del libro a disponible.
    
    print("\n--- Devolver Libro ---")
    if not prestamos:
        print("No hay libros prestados actualmente.")
        return

    print("Libros actualmente prestados:")
    for codigo_libro, info_prestamo in prestamos.items():
        if codigo_libro in libros and info_prestamo["usuario_id"] in usuarios:
            print(f"  Código: {codigo_libro}, Título: {libros[codigo_libro]['titulo']}, Prestado a: {usuarios[info_prestamo['usuario_id']]['nombre']}")

    codigo_libro = validar_entero("Ingrese el código del libro a devolver: ")

    if codigo_libro not in libros:
        print("Error: El código del libro no existe.")
    elif libros[codigo_libro]["disponible"]:
        print(f"El libro '{libros[codigo_libro]['titulo']}' no está prestado.")
    elif codigo_libro in prestamos:
        # Actualizar el estado del libro
        libros[codigo_libro]["disponible"] = True
        # Eliminar el registro de préstamo
        del prestamos[codigo_libro]
        print(f"El libro '{libros[codigo_libro]['titulo']}' ha sido devuelto exitosamente.")
    else:
        print("Error: El libro no se encuentra en la lista de préstamos.")


def mostrar_estadisticas():

    #Muestra estadísticas de la biblioteca, incluyendo:
    #- Número total de libros y usuarios.
    #- Libros más prestados.
    #- Usuarios con más préstamos.

    print("--- Estadísticas de la Biblioteca ---")

    # Número total de libros y usuarios
    print(f"Número total de libros: {len(libros)}")
    print(f"Número total de usuarios: {len(usuarios)}")

    # Contar préstamos por libro
    conteo_prestamos_libros = {}
    for codigo_libro in prestamos:
        conteo_prestamos_libros[codigo_libro] = conteo_prestamos_libros.get(codigo_libro, 0) + 1

    # Libros más prestados
    if conteo_prestamos_libros:
        # Ordenar los libros por el número de préstamos en orden descendente
        libros_mas_prestados = sorted(conteo_prestamos_libros.items(), key=lambda item: item[1], reverse=True)
        print("\nLibros más prestados:")
        for codigo_libro, cantidad in libros_mas_prestados:
            if codigo_libro in libros:
                print(f"  - '{libros[codigo_libro]['titulo']}' (Préstamos: {cantidad})")
    else:
        print("\nNo hay préstamos registrados para mostrar estadísticas de libros.")

    # Contar préstamos por usuario
    conteo_prestamos_usuarios = {}
    for info_prestamo in prestamos.values():
        usuario_id = info_prestamo["usuario_id"]
        conteo_prestamos_usuarios[usuario_id] = conteo_prestamos_usuarios.get(usuario_id, 0) + 1

    # Usuarios con más préstamos
    if conteo_prestamos_usuarios:
        # Ordenar los usuarios por el número de préstamos en orden descendente
        usuarios_con_mas_prestamos = sorted(conteo_prestamos_usuarios.items(), key=lambda item: item[1], reverse=True)
        print("\nUsuarios con más préstamos:")
        for usuario_id, cantidad in usuarios_con_mas_prestamos:
            if usuario_id in usuarios:
                print(f"  - '{usuarios[usuario_id]['nombre']}' (Préstamos: {cantidad})")
    else:
        print("\nNo hay préstamos registrados para mostrar estadísticas de usuarios.")

def mostrar_menu():     #Muestra el menú principal de opciones al usuario.
    
    print("--- Gestor de Biblioteca Digital ---")
    print("1. Registrar libro")
    print("2. Registrar usuario")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Mostrar estadísticas")
    print("6. Salir")

def main():     #Función principal que ejecuta el bucle del menú interactivo.

    while True:
        mostrar_menu()
        opcion = validar_entero("Seleccione una opción: ")

        if opcion == 1:
            registrar_libro()
        elif opcion == 2:
            registrar_usuario()
        elif opcion == 3:
            prestar_libro()
        elif opcion == 4:
            devolver_libro()
        elif opcion == 5:
            mostrar_estadisticas()
        elif opcion == 6:
            print("¡Gracias por usar el Gestor de Biblioteca Digital! Hasta luego.")
            break
        else:
            print("Opción inválida. Por favor, intente de nuevo.")

# Punto de entrada del programa
if __name__ == "__main__":  #permiten que el código dentro de ese bloque se ejecute solo cuando el archivo 
    main()                  #es el programa principal que se está ejecutando