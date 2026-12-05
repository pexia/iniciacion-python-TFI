#CAPA DE ACCESO A DATOS (SQLite)
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from decimal import Decimal

DB_NAME = "productos.db"
VERSION_ESQUEMA = 1 #1 = precios guardados en centavos (columna price_cents)


@contextmanager
def conexion():
    """Abre una conexión a la base, la entrega y garantiza su cierre.

    Combina dos cosas que 'with sqlite3.connect(...)' por sí solo NO hace:
    el 'with conn' interno hace COMMIT si el bloque termina bien o
    ROLLBACK si hay una excepción, pero no cierra la conexión; por eso
    el 'finally' llama a conn.close() siempre. row_factory = sqlite3.Row
    permite acceder a las columnas por nombre (fila['name']) en vez de
    por posición (fila[1]).

    Uso:
        with conexion() as conn:
            conn.execute("...", (parametros,))
    """
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def _a_centavos(precio):
    """Convierte un Decimal en centavos enteros (Decimal('125.50') -> 12550).

    Por qué centavos: los float no representan bien los decimales
    (0.1 + 0.2 da 0.30000000000000004). Guardar el dinero como entero
    de centavos evita ese error. El precio llega ya validado con a lo
    sumo 2 decimales, así que la conversión es exacta.
    """
    return int(precio.scaleb(2).to_integral_value())


def _de_centavos(centavos):
    """Convierte centavos enteros en Decimal (12550 -> Decimal('125.50'))."""
    return Decimal(centavos).scaleb(-2)


def _fila_a_dict(fila):
    """Convierte una fila de sqlite3 en el dict que usa el resto del programa.

    - La fecha se guarda como texto ISO y acá vuelve a ser datetime.
    - El precio se guarda en centavos (price_cents) y acá vuelve a ser
      Decimal bajo la key 'price', así el resto del programa no se entera
      de cómo se almacena.
    """
    producto = dict(fila)
    producto['date'] = datetime.fromisoformat(producto['date'])
    producto['price'] = _de_centavos(producto.pop('price_cents'))
    return producto


def crear_tabla():
    """Prepara la base al iniciar el programa: crea la tabla o migra la vieja.

    Usa PRAGMA user_version (un número guardado dentro del propio
    archivo .db) para saber en qué versión de esquema está la base:
      - Base nueva: crea la tabla con precios en centavos.
      - Base vieja (versión 0, precios enteros en pesos): la migra
        renombrando la columna price -> price_cents y multiplicando por
        100, así los precios ya cargados se conservan.
    El BEGIN explícito hace que la migración sea una sola transacción:
    o se aplica completa o no se aplica.

    Columnas:
    - id: clave primaria autoincremental, la genera SQLite.
    - name UNIQUE: segunda defensa contra duplicados.
    - price_cents CHECK (> 0): la base también valida el precio.
    """
    with conexion() as conn:
        existe = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'productos'"
        ).fetchone()
        version = conn.execute("PRAGMA user_version").fetchone()[0]
        if not existe:
            conn.execute("""
                CREATE TABLE productos (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    name        TEXT    NOT NULL UNIQUE,
                    category    TEXT    NOT NULL,
                    price_cents INTEGER NOT NULL CHECK (price_cents > 0),
                    date        TEXT    NOT NULL
                )
            """)
        elif version < 1:
            conn.execute("BEGIN")
            conn.execute("ALTER TABLE productos RENAME COLUMN price TO price_cents")
            conn.execute("UPDATE productos SET price_cents = price_cents * 100")
        conn.execute(f"PRAGMA user_version = {VERSION_ESQUEMA}")


# ---------- CREATE ----------
def insertar_producto(name, category, price):
    """Inserta un producto nuevo y devuelve su dict (ya con el id asignado).

    'price' es un Decimal; se guarda en centavos. Los '?' son parámetros:
    sqlite3 los reemplaza de forma segura. Nunca armar la consulta con
    f-strings, porque abre la puerta a SQL injection.
    """
    fecha = datetime.now()
    with conexion() as conn:
        cursor = conn.execute(
            "INSERT INTO productos (name, category, price_cents, date) VALUES (?, ?, ?, ?)",
            (name, category, _a_centavos(price), fecha.isoformat())
        )
    return {'id': cursor.lastrowid, 'name': name, 'category': category,
            'price': price, 'date': fecha}


# ---------- READ ----------
def obtener_productos():
    """Devuelve la lista de todos los productos (list de dicts), ordenados por id."""
    with conexion() as conn:
        filas = conn.execute("SELECT * FROM productos ORDER BY id").fetchall()
    return [_fila_a_dict(f) for f in filas]


def obtener_producto(id_producto):
    """Devuelve el dict del producto con ese id, o None si no existe."""
    with conexion() as conn:
        fila = conn.execute("SELECT * FROM productos WHERE id = ?", (id_producto,)).fetchone()
    return _fila_a_dict(fila) if fila else None


def buscar_productos(termino):
    """Devuelve los productos cuyo nombre contiene 'termino' (coincidencia parcial).

    instr(name, ?) > 0 es el equivalente SQL del operador 'in' de Python
    entre strings. Se eligió en vez de LIKE '%...%' porque LIKE trata
    '%' y '_' como comodines y habría que escaparlos.
    """
    with conexion() as conn:
        filas = conn.execute(
            "SELECT * FROM productos WHERE instr(name, ?) > 0 ORDER BY id", (termino,)
        ).fetchall()
    return [_fila_a_dict(f) for f in filas]


def contar_productos():
    """Devuelve la cantidad de productos guardados."""
    with conexion() as conn:
        return conn.execute("SELECT COUNT(*) FROM productos").fetchone()[0]


def existe_nombre(name, excluir_id=None):
    """True si ya hay un producto con ese nombre.

    excluir_id sirve al modificar: un producto no debe "chocar" consigo
    mismo si conserva su nombre.
    """
    consulta = "SELECT 1 FROM productos WHERE name = ?"
    params = [name]
    if excluir_id is not None:
        consulta += " AND id != ?"
        params.append(excluir_id)
    with conexion() as conn:
        return conn.execute(consulta, params).fetchone() is not None


# ---------- UPDATE ----------
def actualizar_producto(id_producto, name, category, price):
    """Actualiza nombre, categoría y precio (Decimal) de un producto; la fecha de alta no cambia.

    Returns:
        bool: True si se modificó una fila, False si el id no existía
            (cursor.rowcount indica cuántas filas afectó la consulta).
    """
    with conexion() as conn:
        cursor = conn.execute(
            "UPDATE productos SET name = ?, category = ?, price_cents = ? WHERE id = ?",
            (name, category, _a_centavos(price), id_producto)
        )
    return cursor.rowcount > 0


# ---------- DELETE ----------
def eliminar_producto(id_producto):
    """Borra el producto con ese id. Devuelve True si borró una fila, False si no existía."""
    with conexion() as conn:
        cursor = conn.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
    return cursor.rowcount > 0
