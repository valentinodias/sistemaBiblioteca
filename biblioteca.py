# ACTIVIDAD 2: Sistema de Gestión de Biblioteca
# Estructuras de Datos: LISTAS, PILA y ARREGLO
# Autores: VALENTINA CHAVEZ DIAZ - JOHAN DAVID GUILLEN BECERRA

# LISTAS
libros = []
usuarios = []

# PILA
historial = []

# ARREGLO
categorias = ["Ficción", "Ciencia", "Historia", "Arte", "Biografía"]

def registrar_libro():
    print("\n--- REGISTRAR LIBRO ---")
    
    # VALIDACIÓN ISBN 
    while True:
        isbn = input("Ingrese el ISBN del libro (solo números, maximo 13): ")
        if isbn.isdigit() and len(isbn) <= 13:
            break
        else:
            print(" ❌ Error: El ISBN debe contener solo números y máximo 13 dígitos.")
    
    titulo = input("Ingrese el título del libro: ")
    autor = input("Ingrese el autor del libro: ")

    # VALIDACIÓN AÑO
    while True:
        año = input("Ingrese el año de publicación (4 dígitos): ")
        if año.isdigit() and len(año) <= 4:
            break
        else:
            print(" ❌ Error: El año debe contener solo números y máximo 4 dígitos.")
    
    # Mostrar categorías del ARREGLO
    print("\nCategorías disponibles:")
    for i, cat in enumerate(categorias, 1):
        print(f"{i}. {cat}")
    
    try:
        cat_num = int(input("Seleccione categoría (número): "))
        categoria = categorias[cat_num - 1] if 1 <= cat_num <= len(categorias) else "General"
    except (ValueError, IndexError):
        categoria = "General"
    
    # Verificar si ya existe
    for libro in libros:
        if libro['isbn'] == isbn:
            print("Error: ❌ Este ISBN ya existe en la biblioteca")
            return
    
    # Crear libro y agregarlo a la LISTA
    libro = {
        'isbn': isbn,
        'titulo': titulo,
        'autor': autor,
        'año': año,
        'categoria': categoria,
        'disponible': True,
        'usuario_prestado': None
    }
    
    libros.append(libro)
    print(f" Libro '{titulo}' ✔ agregado a la biblioteca")

def registrar_usuario():
    print("\n--- REGISTRAR USUARIO ---")
    
    # VALIDACIÓN NOMBRE
    while True:
        nombre = input("Ingrese el nombre del usuario: ")
        if nombre.replace(" ", "").isalpha():
            break
        else:
            print(" ❌ Error: El nombre solo debe contener letras.")
    
    # VALIDACIÓN CÉDULA
    while True:
        documento = input("Ingrese el número de documento (solo números, maximo 10 numeros): ")
        if documento.isdigit() and len(documento) <= 10:
            break
        else:
            print(" ❌ Error: El documento debe contener solo números y máximo 10 dígitos.")
    
    # Verificar si ya existe
    for usuario in usuarios:
        if usuario['documento'] == documento:
            print("❌ Error: Este usuario ya está registrado")
            return
    
    # Crear usuario y agregarlo a la LISTA
    usuario = {
        'nombre': nombre,
        'documento': documento,
        'prestados': []
    }
    
    usuarios.append(usuario)
    print(f" Usuario '{nombre}' 👌✔registrado con éxito")

def eliminar_libro():
    print("\n--- ELIMINAR LIBRO ---")
    if not libros:
        print("No hay libros registrados")
        return
    
    isbn = input("Ingrese el ISBN del libro a eliminar: ")
    for libro in libros:
        if libro['isbn'] == isbn:
            if not libro['disponible']:
                print(" No se puede eliminar, el libro está prestado.")
                return
            libros.remove(libro)
            print(f" Libro '{libro['titulo']}' eliminado correctamente.")
            return
    print(" No se encontró un libro con ese ISBN.")

def eliminar_usuario():
    print("\n--- ELIMINAR USUARIO ---")
    if not usuarios:
        print("No hay usuarios registrados")
        return
    
    documento = input("Ingrese el documento del usuario a eliminar: ")
    for usuario in usuarios:
        if usuario['documento'] == documento:
            if usuario['prestados']:
                print(" No se puede eliminar, el usuario tiene libros prestados.")
                return
            usuarios.remove(usuario)
            print(f" Usuario '{usuario['nombre']}' eliminado correctamente.")
            return
    print(" No se encontró un usuario con ese documento.")

def prestar_libro():
    print("\n--- PRESTAR LIBRO ---")
    
    if not libros or not usuarios:
        print("❌ Error: Se necesitan libros y usuarios registrados")
        return
    
    # Mostrar libros disponibles
    disponibles = [libro for libro in libros if libro['disponible']]
    
    if not disponibles:
        print("No hay libros disponibles para préstamo")
        return
    
    print("Libros disponibles:")
    for i, libro in enumerate(disponibles, 1):
        print(f"{i}. {libro['titulo']} - {libro['autor']}")
    
    try:
        libro_num = int(input("Seleccione libro: ")) - 1
        libro = disponibles[libro_num]
    except (ValueError, IndexError):
        print("Selección inválida")
        return
    
    print("Usuarios registrados:")
    for i, usuario in enumerate(usuarios, 1):
        print(f"{i}. {usuario['nombre']} ({usuario['documento']})")
    
    try:
        usuario_num = int(input("Seleccione usuario: ")) - 1
        usuario = usuarios[usuario_num]
    except (ValueError, IndexError):
        print("Selección inválida")
        return
    
    # Realizar préstamo
    libro['disponible'] = False
    libro['usuario_prestado'] = usuario['nombre']
    usuario['prestados'].append(libro['isbn'])
    
    # Agregar a PILA el registro del préstamo
    from datetime import datetime
    registro = {
        'fecha': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'tipo': 'PRÉSTAMO',
        'libro': libro['titulo'],
        'usuario': usuario['nombre'],
        'isbn': libro['isbn']
    }
    historial.append(registro)
    
    print(f" Libro '{libro['titulo']}' prestado a {usuario['nombre']}")

def devolver_libro():
    print("\n--- DEVOLVER LIBRO ---")
    
    # Buscar libros prestados
    prestados = [libro for libro in libros if not libro['disponible']]
    
    if not prestados:
        print("No hay libros prestados actualmente")
        return
    
    print("Libros prestados:")
    for i, libro in enumerate(prestados, 1):
        print(f"{i}. '{libro['titulo']}' prestado a {libro['usuario_prestado']}")
    
    try:
        libro_num = int(input("Seleccione libro a devolver: ")) - 1
        libro = prestados[libro_num]
    except (ValueError, IndexError):
        print("Selección inválida")
        return
    
    # Encontrar usuario y realizar devolución
    usuario = None
    for u in usuarios:
        if libro['isbn'] in u['prestados']:
            usuario = u
            break
    
    if usuario:
        libro['disponible'] = True
        nombre_usuario = libro['usuario_prestado']
        libro['usuario_prestado'] = None
        usuario['prestados'].remove(libro['isbn'])
        
        # Agregar a PILA el registro de la devolución
        from datetime import datetime
        registro = {
            'fecha': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'tipo': 'DEVOLUCIÓN',
            'libro': libro['titulo'],
            'usuario': nombre_usuario,
            'isbn': libro['isbn']
        }
        historial.append(registro)
        
        print(f" Libro '{libro['titulo']}' devuelto por {nombre_usuario}")
    else:
        print("❌ Error en la devolución")

def mostrar_libros():
    print("\n--- LIBROS EN LA BIBLIOTECA ---")
    if not libros:
        print("No hay libros registrados")
    else:
        for i, libro in enumerate(libros, 1):
            estado = "Disponible" if libro['disponible'] else f"Prestado a: {libro['usuario_prestado']}"
            print(f"{i}. {libro['titulo']} - {libro['autor']} ({libro['año']}) - {estado}")

def mostrar_usuarios():
    print("\n--- USUARIOS REGISTRADOS ---")
    if not usuarios:
        print("No hay usuarios registrados")
    else:
        for i, usuario in enumerate(usuarios, 1):
            print(f"{i}. {usuario['nombre']} - Doc: {usuario['documento']} - Préstamos: {len(usuario['prestados'])}")

def mostrar_historial():
    print("\n--- HISTORIAL DE PRÉSTAMOS ---")
    
    if not historial:
        print("No hay registros en el historial")
        return
    
    print("Historial (más recientes primero - PILA):")
    print("Fecha               Tipo         Libro                    Usuario")
    print("-" * 70)
    
    # Mostrar PILA desde el final
    for i in range(len(historial) - 1, -1, -1):
        reg = historial[i]
        print(f"{reg['fecha']:<18} {reg['tipo']:<12} {reg['libro'][:20]:<22} {reg['usuario']}")

def menu():
    while True:
        print("\n--- SISTEMA DE BIBLIOTECA ---")
        print("1. Registrar libro")
        print("2. Registrar usuario") 
        print("3. Prestar libro")
        print("4. Devolver libro")
        print("5. Mostrar libros")
        print("6. Mostrar usuarios")
        print("7. Historial de préstamos")
        print("8. Eliminar libro")
        print("9. Eliminar usuario")
        print("10. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            registrar_libro()
        elif opcion == '2':
            registrar_usuario()
        elif opcion == '3':
            prestar_libro()
        elif opcion == '4':
            devolver_libro()
        elif opcion == '5':
            mostrar_libros()
        elif opcion == '6':
            mostrar_usuarios()
        elif opcion == '7':
            mostrar_historial()
        elif opcion == '8':
            eliminar_libro()
        elif opcion == '9':
            eliminar_usuario()
        elif opcion == '10':
            print("👋 Saliendo del programa...")
            break
        else:
            print("❌ Opción no válida. Intente de nuevo.")

# Ejecutar el menú
if __name__ == "__main__":
    menu()
