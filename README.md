# 📚 Sistema de Gestión de Biblioteca  

## 📌 Descripción  
Este proyecto corresponde a la **Actividad 2** de Programación en Python.  
El objetivo es desarrollar un **sistema de gestión de biblioteca** que permita registrar, prestar y devolver libros, administrar usuarios y llevar un historial de movimientos.  

Se utilizan estructuras de datos como **listas, pila y arreglos** para organizar la información.  

👩‍💻 Autores:  
- **Valentina Chávez Díaz**  
- **Johan David Guillen Becerra**  

---

## ⚙️ Estructuras de datos utilizadas  

- **Listas**  
  - `libros`: almacena todos los libros registrados en la biblioteca.  
  - `usuarios`: almacena los usuarios registrados.  

- **Pila**  
  - `historial`: guarda el registro de préstamos y devoluciones.  
    - Se maneja como una **pila**, mostrando siempre los registros más recientes primero.  

- **Arreglo**  
  - `categorias`: contiene categorías fijas para clasificar los libros (ej. Ficción, Ciencia, Historia, Arte, Biografía).  

---

## 📂 Funcionalidades  

### 🔹 Registro de datos  
1. **Registrar libro (`registrar_libro`)**  
   - Se piden datos del libro: ISBN, título, autor, año y categoría.  
   - Validaciones:  
     - ISBN solo numérico y máximo 13 dígitos.  
     - Año de publicación solo numérico y máximo 4 dígitos.  
   - Evita duplicados revisando el ISBN.  
   - Cada libro se guarda con esta estructura:  
     ```python
     {
         'isbn': '1234567890123',
         'titulo': 'Ejemplo',
         'autor': 'Autor',
         'año': '2020',
         'categoria': 'Ciencia',
         'disponible': True,
         'usuario_prestado': None
     }
     ```

2. **Registrar usuario (`registrar_usuario`)**  
   - Se piden datos del usuario: nombre y número de documento.  
   - Validaciones:  
     - Nombre solo con letras.  
     - Documento solo numérico y máximo 10 dígitos.  
   - Evita duplicados revisando el documento.  
   - Cada usuario se guarda con esta estructura:  
     ```python
     {
         'nombre': 'Juan Pérez',
         'documento': '1234567890',
         'prestados': []   # lista de ISBN de libros prestados
     }
     ```

---

### 🔹 Gestión de datos  
3. **Eliminar libro (`eliminar_libro`)**  
   - Permite eliminar un libro siempre y cuando no esté prestado.  

4. **Eliminar usuario (`eliminar_usuario`)**  
   - Permite eliminar un usuario siempre y cuando no tenga libros prestados.  

---

### 🔹 Préstamos y devoluciones  
5. **Prestar libro (`prestar_libro`)**  
   - Muestra los libros disponibles y los usuarios registrados.  
   - Asigna un libro a un usuario, marcándolo como no disponible.  
   - Registra el préstamo en la pila `historial`:  
     ```python
     {
         'fecha': '2025-10-01 15:30',
         'tipo': 'PRÉSTAMO',
         'libro': 'El Quijote',
         'usuario': 'Juan Pérez',
         'isbn': '1234567890123'
     }
     ```

6. **Devolver libro (`devolver_libro`)**  
   - Muestra los libros actualmente prestados.  
   - Marca el libro como disponible y elimina la referencia del usuario.  
   - Registra la devolución en el historial con tipo `"DEVOLUCIÓN"`.  

---

### 🔹 Visualización  
7. **Mostrar libros (`mostrar_libros`)**  
   - Lista todos los libros registrados.  
   - Indica si están disponibles o prestados (y a quién).  

8. **Mostrar usuarios (`mostrar_usuarios`)**  
   - Lista todos los usuarios con su documento y cantidad de libros prestados.  

9. **Mostrar historial (`mostrar_historial`)**  
   - Lista los movimientos de préstamos y devoluciones en orden cronológico inverso (últimos primero).  
   - Se muestra en formato tabla con fecha, tipo, libro y usuario.  

---

### 🔹 Menú principal  
10. **Menú (`menu`)**  
   - Interfaz principal en consola.  
   - Opciones:  
     1. Registrar libro  
     2. Registrar usuario  
     3. Prestar libro  
     4. Devolver libro  
     5. Mostrar libros  
     6. Mostrar usuarios  
     7. Historial de préstamos  
     8. Eliminar libro  
     9. Eliminar usuario  
     10. Salir  

   - Permite al usuario navegar entre todas las funciones.  

---

## ▶️ Ejecución  

1. Guardar el archivo como `biblioteca.py`.  
2. Ejecutar en consola:  
   ```bash
   python biblioteca.py
