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
    global) evita que las funciones de logica.py dependan de una
    variable definida en otro punto del archivo.
    """
    return COLOR_DELIMITADOR + "*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°*°"

def header():
    """Devuelve el encabezado de columnas de la tabla de productos.

    Los anchos de columna (ID <4, nombre <16, categoría <16, precio <12,
    fecha <18) están hardcodeados aquí y deben coincidir con los de
    formato_producto() y con logica._imprimir_fila() (que imprime el ID
    con ancho <4) para que las columnas queden alineadas; no están
    vinculados automáticamente.
    """
    return COLOR_TITULO + f"{'ID':<4} | {'Nombre':<16} | {'Categoría':<16} | {'Precio':<12} | {'Fecha      | Hora':<18}"

def formato_fecha(fecha):
    """Convierte un datetime en el texto 'dd/mm/aaaa | hh:mm' para mostrar en pantalla."""
    return fecha.strftime("%d/%m/%Y | %H:%M")
    


def formato_producto(prod):
    """Arma la línea de texto con los datos de un producto, lista para imprimir.

    Centraliza el formato: cualquier función que necesite mostrar un
    producto (mostrar_lista, buscar_producto, agregar_producto,
    modificar_producto, eliminar_producto) pasa por acá, así que un
    cambio de formato solo se hace en un lugar. Asume que prod trae las
    keys 'name', 'category', 'price' (un Decimal, se muestra con 2 decimales) y 'date' (un datetime) — si falta
    alguna, la función lanza KeyError en vez de fallar silenciosamente.
    Los productos que vienen de base_datos ya cumplen esto.

    Args:
        prod (dict): diccionario de producto con keys 'name', 'category',
            'price' y 'date'.

    Returns:
        str: la fila formateada, sin el ID (ese se agrega afuera, en quien llama).
    """
    precio_txt = f"${prod['price']:.2f}"
    return f"{COLOR_DATO}{prod['name'].capitalize():<16} {COLOR_DELIMITADOR}| {COLOR_DATO}{prod['category'].capitalize():<16} {COLOR_DELIMITADOR}| {COLOR_PRECIO}{precio_txt:<12} {COLOR_DELIMITADOR}| {COLOR_DATO}{formato_fecha(prod['date']):<18}"
