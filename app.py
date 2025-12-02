import sqlite3 #Importar libreria para manejo de base de datos

DB_NAME = "Parcial1.db"

# Conexion a base de datos y creacion de tabla
def conn():
    return sqlite3.connect(DB_NAME)
#Con la funcion de arriba inicio la conexion al archivo de base de datos y el de abajo verificacion
#y creacon de tabla
def CTabla(): 
    conector = conn()
    cursor = conector.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articulos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            descripcion TEXT
        )
    """)
    conector.commit()
    conector.close()


def RArticulo():
    print("\n--- Registrar articulo ---")

    #Validacion de entrada de datos, no pueden estar vacios o ser numericos negativos
    while True:
        nombre = input("Nombre: ").strip()
        if nombre:
            break
        print("El nombre no puede estar vacío.")

    while True:
        categoria = input("Categoria: ").strip()
        if categoria:
            break
        print("Debe indicar una categoria para el articulo.")

    while True:
        try:
            cantidad = int(input("Cantidad: ").strip())
            if cantidad <= 0:
                print("La cantidad debe ser positiva.")
                continue
            break
        except ValueError:
            print("Cantidad invalida.")

    while True:
        try:
            precio = float(input("Precio unitario: ").strip())
            if precio <= 0:
                print("El precio debe ser positivo.")
                continue
            break
        except ValueError:
            print("Precio invalido.")

    descripcion = input("Descripcion: ").strip()

    conector = conn()
    cursor = conector.cursor()

    #Ejecucion de insercion del articulo a la base de datos
    cursor.execute("""
        INSERT INTO articulos (nombre, categoria, cantidad, precio, descripcion)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, categoria, cantidad, precio, descripcion))

    conector.commit()
    conector.close()
    #cierre de conexion con la base de datos y mensaje al usuario
    print(f"Articulo '{nombre}' registrado correctamente.")

def BArticulos():
    print("\n--- Buscar articulos ---")
    criterio = input("Buscar por (nombre/categoria): ").strip().lower()

    if criterio not in ["nombre", "categoria"]:
        print("Debe colocar 'nombre' o 'categoria'.")
        return

    valor = input(f"Ingrese el {criterio}: ").strip()

    conector = conn()
    cursor = conector.cursor()
    #Consulta a la base de datos donde lo buscado se encuentre en cualquier espacio del campo

    cursor.execute(f"SELECT * FROM articulos WHERE {criterio} LIKE ?", ('%' + valor + '%',))
    resultados = cursor.fetchall()

    conector.close()
    #Cierre de conexion y muestra de datos
    if resultados:
        print("\nResultados encontrados:")
        for art in resultados:
            print(f"[ID {art[0]}] {art[1]} - {art[2]} | Cant: {art[3]} | Precio: {art[4]} | {art[5]}")
    else:
        print("No hay coincidencias.")


def EArticulo():
    print("\n--- Editar articulo ---")

    try:
        id_art = int(input("ID del articulo: ").strip())
    except ValueError:
        print("ID invalido.")
        return

    conector = conn()
    cursor = conector.cursor()

    cursor.execute("SELECT * FROM articulos WHERE id = ?", (id_art,))
    articulo = cursor.fetchone()

    if not articulo:
        print("No existe articulo.")
        conector.close()
        return

    print(f"\nEditando: {articulo[1]} (Categoria: {articulo[2]})")
    print("Deja el campo vacio para no modificarlo.")

    campos = {
        "nombre": input(f"Nombre ({articulo[1]}): ").strip(),
        "categoria": input(f"Categoria ({articulo[2]}): ").strip(),
        "cantidad": input(f"Cantidad ({articulo[3]}): ").strip(),
        "precio": input(f"Precio ({articulo[4]}): ").strip(),
        "descripcion": input(f"Descripcion ({articulo[5]}): ").strip()
    }

    valores = []
    set_clause = []

    for campo, valor in campos.items():
        if valor:
            if campo in ["cantidad", "precio"]:
                try:
                    valor = int(valor) if campo == "cantidad" else float(valor)
                except ValueError:
                    print(f"{campo.capitalize()} invalido.")
                    conector.close()
                    return
            set_clause.append(f"{campo} = ?")
            valores.append(valor)

    if not set_clause:
        print("No se realizaron cambios.")
        conector.close()
        return

    valores.append(id_art)

    query = f"UPDATE articulos SET {', '.join(set_clause)} WHERE id = ?"
    cursor.execute(query, valores)
    conector.commit()
    conector.close()

    print("Articulo actualizado correctamente.")

def EArticulo():
    print("\n--- Eliminar ---")

    try:
        id_art = int(input("ID del articulo a eliminar: ").strip())
    except ValueError:
        print("ID invalido.")
        return

    conector = conn()
    cursor = conector.cursor()

    cursor.execute("SELECT * FROM articulos WHERE id = ?", (id_art,))
    articulo = cursor.fetchone()

    if not articulo:
        print("No existe un articulo con ese ID.")
        conector.close()
        return

    confirm = input(f"¿Eliminar '{articulo[1]}'? (s/n): ").strip().lower()
    if confirm != "s":
        print("Operacion cancelada.")
        conector.close()
        return

    cursor.execute("DELETE FROM articulos WHERE id = ?", (id_art,))
    conector.commit()
    conector.close()

    print("Articulo eliminado correctamente.")

# 6. Listar articulos
def ListArticulos():
    print("\n--- Lista de articulos ---")
    conector = conn()
    cursor = conector.cursor()

    cursor.execute("SELECT * FROM articulos")
    articulos = cursor.fetchall()

    conector.close()

    if not articulos:
        print("No hay registros.")
        return

    for art in articulos:
        print(f"[ID {art[0]}] {art[1]} - {art[2]} | Cant: {art[3]} | Precio: {art[4]} | {art[5]}")



CTabla() #Llamado a la funcion para crear la tabla si no existe en la base de datos
while True:
        print("\n===== MENU =====")
        print("1. Registrar articulo")
        print("2. Buscar articulos")
        print("3. Editar articulo")
        print("4. Eliminar articulo")
        print("5. Listar articulos")
        print("6. Salir")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            RArticulo()
        elif opcion == "2":
            BArticulos()
        elif opcion == "3":
            EArticulo()
        elif opcion == "4":
            EArticulo()
        elif opcion == "5":
            ListArticulos()
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion invalida.")

