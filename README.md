# Gestor de Productos (consola)

Programa de consola en Python para administrar un catálogo de productos (nombre, categoría, precio y fecha de alta). Los datos se guardan en una base de datos **SQLite**, por lo que persisten entre ejecuciones.

## Funcionalidades (CRUD)

| Opción | Operación | Descripción |
|--------|-----------|-------------|
| 1 | Create | Agrega productos de forma continua (ENTER vacío para volver al menú). |
| 2 | Read | Muestra todos los productos con su ID, precio y fecha de alta. |
| 3 | Read | Busca por coincidencia parcial de nombre (`cam` encuentra `campera`). |
| 4 | Update | Modifica nombre, categoría y/o precio; ENTER mantiene el valor actual. |
| 5 | Delete | Elimina un producto por ID, con confirmación `s/n`. |
| 0 | — | Salir. |

Validaciones incluidas:

- No se permiten nombres repetidos (se controla en Python y también con `UNIQUE` en la base).
- Nombre y categoría no pueden quedar vacíos.
- El precio debe ser mayor a 0, con hasta **2 decimales**. Acepta punto o coma (`1250.50` o `1250,50`).
- Los IDs ingresados se verifican contra la base de datos.

## Requisitos

- Python **3.10 o superior** (se usa `match`/`case`).
- Librería [`colorama`](https://pypi.org/project/colorama/) para los colores en consola.

```bash
pip install colorama
```

`sqlite3` y `decimal` vienen incluidos en Python, no hace falta instalarlos.

## Cómo ejecutarlo

Desde la carpeta del proyecto:

```bash
python main.py
```

La primera vez se crea automáticamente el archivo `productos.db` con su tabla.

## Estructura del proyecto

```
.
├── main.py           # Punto de entrada y menú principal
├── logica.py         # Operaciones del CRUD (qué hace cada opción del menú)
├── validacion.py     # Ingreso por teclado y validaciones
├── presentacion.py   # Colores y formato de lo que se imprime
├── base_datos.py     # Acceso a SQLite: única capa que ejecuta SQL
└── productos.db      # Base de datos (se genera sola, no se versiona)
```

Flujo de dependencias: `main` → `logica` → (`validacion`, `presentacion`, `base_datos`). Solo `base_datos.py` conoce SQL; si se cambia el motor de base de datos, es el único archivo a modificar.

## Base de datos

Tabla `productos`:

| Columna | Tipo | Detalle |
|---------|------|---------|
| `id` | INTEGER | Clave primaria autoincremental. |
| `name` | TEXT | Obligatorio y único. |
| `category` | TEXT | Obligatoria. |
| `price_cents` | INTEGER | Precio en **centavos**, debe ser mayor a 0. |
| `date` | TEXT | Fecha y hora de alta en formato ISO 8601. |

### Por qué el precio se guarda en centavos

Los números `float` no representan bien los decimales (`0.1 + 0.2` da `0.30000000000000004`). Por eso el precio se maneja como `Decimal` dentro del programa y se guarda como entero de centavos en la base (`125.50` → `12550`). La conversión ocurre solo en `base_datos.py`; el resto del programa trabaja con `Decimal`.

### Migración automática

Si ya existía un `productos.db` de una versión anterior (precios enteros en una columna `price`), al iniciar el programa se migra solo: la columna pasa a `price_cents` y los valores se multiplican por 100, conservando los precios cargados. La versión del esquema se guarda con `PRAGMA user_version`.

> Recomendación: antes de actualizar, hacer una copia de seguridad de `productos.db`.

## Conceptos aplicados

- Consultas parametrizadas (`?`) para evitar SQL injection.
- Context manager propio (`conexion()`) que hace commit/rollback y siempre cierra la conexión.
- Separación en capas: presentación, validación, lógica y acceso a datos.
- Validación con expresión regular (`re.fullmatch`) para el precio.
- Migración de esquema versionada con `PRAGMA user_version`.

## Posibles mejoras

- Ordenar la lista por precio, categoría o fecha.
- Filtrar productos por categoría.
- Agregar un campo `stock`.
- Escribir tests con `unittest` para `base_datos.py` usando una base temporal.
