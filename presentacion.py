from colorama import init, Fore, Style
import datetime

#Estilos para colorama:

init(autoreset=True) #funcion que reinicia los colores aplicados por colorama al final de cada print

COLOR_GENERAL = Fore.CYAN + Style.BRIGHT
COLOR_TITULO = COLOR_GENERAL
COLOR_DELIMITADOR = COLOR_GENERAL
COLOR_MENU = COLOR_GENERAL
COLOR_EXITO = Fore.GREEN
COLOR_ERROR = Fore.RED
COLOR_ADVERTENCIA = Fore.YELLOW
COLOR_DATO = Fore.WHITE + Style.BRIGHT
COLOR_PRECIO = COLOR_DATO
COLOR_INPUT = COLOR_GENERAL

def delimiter():
    """Devuelve la línea decorativa fija usada para separar secciones en pantalla.

    No recibe parámetros ni depende de nada externo: siempre devuelve
    el mismo string. Convertirla en función (en vez de una variable
    global) evita que mostrar_lista, buscar_producto y eliminar_producto
    dependan de una variable definida en otro punto del archivo.
    """
    return COLOR_DELIMITADOR + "*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°"

def header():
    """Devuelve el encabezado de columnas de la tabla de productos.

    Los anchos de columna (<2, <10, ^10, >4) están hardcodeados aquí y
    deben coincidir con los que usa formato_producto() para que las
    columnas queden alineadas; si se cambia uno hay que cambiar el otro
    a mano, no están vinculados automáticamente.
    """
    return COLOR_TITULO + f"{'N°':<2} | {'Nombre':<16} | {'Categoría':<16} | {'Precio':<8} | {'Fecha      | Hora':<18}"

def formato_fecha(fecha):
    return fecha.strftime("%d/%m/%Y | %H:%M")
    


def formato_producto(prod):
    """Arma la línea de texto con los datos de un producto, lista para imprimir.

    Centraliza el formato que antes estaba repetido en varios lugares
    del código: cualquier función que necesite mostrar un producto
    (mostrar_lista, buscar_producto, eliminar_producto, agregar_producto)
    pasa por acá, así que un cambio de formato solo se hace en un lugar.
    Asume que prod trae exactamente las keys 'name', 'category' y
    'price' — si falta alguna, la función lanza KeyError en vez de
    fallar silenciosamente.

    Args:
        prod (dict): diccionario de producto con keys 'name', 'category', 'price'.

    Returns:
        str: la fila formateada, sin el número de índice (ese se agrega
            afuera, en quien llama).
    """
    return f"{COLOR_DATO}{prod['name'].capitalize():<16} {COLOR_DELIMITADOR}| {COLOR_DATO}{prod['category'].capitalize():<16} {COLOR_DELIMITADOR}| {COLOR_PRECIO}${prod['price']:<7} {COLOR_DELIMITADOR}| {COLOR_DATO}{formato_fecha(prod['date']):<18}"

