import base_datos
import validacion
from presentacion import COLOR_DELIMITADOR, COLOR_DATO, COLOR_EXITO, COLOR_ADVERTENCIA, COLOR_TITULO, COLOR_INPUT, formato_producto, header, delimiter

def _imprimir_fila(prod):
    """Imprime una fila de la tabla: ID de la base + datos del producto.

    Centraliza lo que antes se repetía (con formatos distintos) en
    mostrar_lista y buscar_producto. El ancho <4 del ID debe coincidir
    con el del header() en presentacion.py.
    """
    print(COLOR_DATO + f"{prod['id']:<4} {COLOR_DELIMITADOR}| {formato_producto(prod)}")

# ---------- CREATE ----------
def nuevo_item():
    """Da de alta productos en la base hasta que el usuario corta con un enter vacío.

    Es un bucle de "carga continua": después de agregar un producto no
    vuelve al menú, sigue preguntando por el siguiente nombre. El único
    punto de salida es el 'if not name_input: break'; un nombre repetido
    hace 'continue' y salta directo a pedir un nombre nuevo, sin tocar
    categoría ni precio en ese intento. Ya no recibe una lista: los
    datos viven en la base y persisten entre ejecuciones.
    """
    print(COLOR_TITULO + "<<AGREGAR PRODUCTOS>>")
    print(delimiter())
    while True:
        name_input = input(f"{COLOR_INPUT}Ingrese el nombre del producto | PRESIONE ENTER PARA VOLVER AL MENU \n").strip().lower()
        if not name_input:
            break
        if validacion.comprobar_repetido(name_input):
            continue
        category_input = validacion.ingresar_validar_str('categoria')
        price_input = validacion.ingresar_validar_precio('precio')
        agregar_producto(name_input, category_input, price_input)

def agregar_producto(name, cate, price):
    """Guarda el producto en la base e imprime la confirmación.

    La forma del producto (columnas) ahora se define en la tabla, dentro
    de base_datos.crear_tabla(); si se agrega un campo nuevo hay que
    tocar ahí, en insertar_producto y en actualizar_producto.
    """
    producto = base_datos.insertar_producto(name, cate, price)
    print(COLOR_EXITO + f"Agregado: {formato_producto(producto)} \n")

# ---------- READ ----------
def mostrar_lista():
    """Imprime todos los productos guardados en la base, con su ID real.

    La columna ahora es el ID de la base (no una numeración visual
    1..N), porque ese mismo ID es el que se usa para modificar o eliminar.
    """
    print(COLOR_TITULO + "<<LISTA DE PRODUCTOS>>")
    print("\n")
    product_list = base_datos.obtener_productos()
    if not product_list:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, agregue productos y vuelva a intentar \n")
    else:
        print(header())
        print(delimiter())
        for prod in product_list:
            _imprimir_fila(prod)

def buscar_producto():
    """Busca productos por coincidencia parcial de nombre, repitiendo hasta un enter vacío.

    La coincidencia parcial ahora la resuelve SQLite (instr) en vez de
    un bucle for con 'in'; el resultado es el mismo: "cam" encuentra
    "campera" y "remera camuflada". Se muestran todas las coincidencias.
    """
    if base_datos.contar_productos() == 0:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, agregue productos y vuelva a intentar \n")
        return
    print(COLOR_TITULO + "<<BUSCAR PRODUCTOS>>  ")
    print(delimiter())
    while True:
        search = input(f"{COLOR_INPUT}Escriba el nombre del producto | PRESIONE ENTER PARA VOLVER AL MENU \n").strip().lower()
        if not search:
            break
        resultados = base_datos.buscar_productos(search)
        if not resultados:
            print(COLOR_ADVERTENCIA + ">> No se encontraron coincidencias \n")
            continue
        print(header())
        print(delimiter())
        for prod in resultados:
            _imprimir_fila(prod)

# ---------- UPDATE ----------
def modificar_producto():
    """Modifica nombre, categoría y/o precio de un producto existente (opción nueva).

    Flujo: se muestra la lista, se pide el ID (enter vacío cancela) y
    se pide cada campo con su valor actual como referencia; dejar un
    campo vacío lo mantiene igual. Al cambiar el nombre se verifica que
    no choque con OTRO producto (excluir_id), pero conservar el propio
    nombre es válido. La fecha de alta no se modifica.
    """
    if base_datos.contar_productos() == 0:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, no es posible modificar productos \n")
        return
    print(COLOR_TITULO + "<<MODIFICAR PRODUCTO>>  ")
    print(delimiter())
    mostrar_lista()
    producto = validacion.ingresar_producto_existente("Ingrese el ID del producto a modificar | PRESIONE ENTER PARA VOLVER AL MENU")
    if not producto:
        return
    while True:
        nuevo_nombre = validacion.ingresar_validar_str('nombre', actual=producto['name'])
        if not validacion.comprobar_repetido(nuevo_nombre, excluir_id=producto['id']):
            break
    nueva_categoria = validacion.ingresar_validar_str('categoria', actual=producto['category'])
    nuevo_precio = validacion.ingresar_validar_precio('precio', actual=producto['price'])
    if base_datos.actualizar_producto(producto['id'], nuevo_nombre, nueva_categoria, nuevo_precio):
        actualizado = {**producto, 'name': nuevo_nombre, 'category': nueva_categoria, 'price': nuevo_precio}
        print(COLOR_EXITO + f"Producto modificado: {formato_producto(actualizado)} \n")

# ---------- DELETE ----------
def eliminar_producto():
    """Borra de la base el producto cuyo ID indique el usuario, previa confirmación.

    Como el borrado ahora es permanente (queda en el archivo .db), se
    agrega una confirmación s/n. El ID se valida contra la base con
    ingresar_producto_existente; un enter vacío cancela.
    """
    if base_datos.contar_productos() == 0:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, no es posible eliminar productos \n")
        return
    print(COLOR_TITULO + "<<ELIMINAR PRODUCTO>>  ")
    print(delimiter())
    mostrar_lista()
    producto = validacion.ingresar_producto_existente("Ingrese el ID del producto a eliminar | PRESIONE ENTER PARA VOLVER AL MENU")
    if not producto:
        return
    confirmar = input(f"{COLOR_INPUT}¿Eliminar '{producto['name'].capitalize()}'? (s/n) \n").strip().lower()
    if confirmar == 's':
        if base_datos.eliminar_producto(producto['id']):
            print(COLOR_EXITO + f"Producto eliminado: {formato_producto(producto)}")
    else:
        print(COLOR_ADVERTENCIA + "Eliminación cancelada \n")
