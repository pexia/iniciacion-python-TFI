#INGRESOS Y VALIDACIONES
import re
from decimal import Decimal
import base_datos
from presentacion import COLOR_ERROR, COLOR_ADVERTENCIA, COLOR_INPUT

def ingresar_validar_precio(campo, actual=None):
    """Pide un precio y lo acepta solo si es un número positivo con hasta 2 decimales.

    Reemplaza a la validación de enteros (isdigit): ahora se usa una
    expresión regular, r'\\d{1,12}([.]\\d{1,2})?'. Significa: de 1 a 12
    dígitos, y opcionalmente un punto seguido de 1 o 2 decimales.
    fullmatch exige que TODO el texto cumpla el patrón, así que
    descarta negativos, letras, notación científica ("1e5"), separador
    de miles y 3 o más decimales. Antes se cambia la coma por punto,
    porque en Argentina es habitual escribir 125,50. El tope de 12
    dígitos evita desbordar el entero de 64 bits de SQLite al convertir
    a centavos.

    Se devuelve un Decimal (no un float) para no arrastrar errores de
    coma flotante. Luego se descarta el "0" / "0.00" con > 0.

    Si se pasa 'actual' (modo edición), dejar el input vacío devuelve
    ese valor actual.

    Args:
        campo (str): nombre del campo, usado solo para armar los mensajes.
        actual (Decimal | None): valor vigente; None en modo alta.

    Returns:
        Decimal: el precio ingresado (o 'actual' si se dejó vacío en modo edición).
    """
    sufijo = f" [actual: {actual:.2f} | ENTER para mantener]" if actual is not None else ""
    while True:
        user_input = input(COLOR_INPUT + f"Ingrese {campo} del producto (ej: 1250.50){sufijo} \n").strip()
        if actual is not None and not user_input:
            return actual
        texto = user_input.replace(",", ".")
        if re.fullmatch(r"\d{1,12}([.]\d{1,2})?", texto) and Decimal(texto) > 0:
            return Decimal(texto)
        print(COLOR_ERROR + f"El valor ingresado para {campo} no es valido, ingrese un numero mayor a 0 con hasta 2 decimales \n")

def ingresar_num_validar_rango(start,stop,input_message,permitir_salir = False):
    """Pide un entero y lo valida contra un rango cerrado [start, stop].

    Es una versión parametrizable de ingresar_validar_num_positivo: en
    vez de un piso fijo en 0, el rango lo define quien llama a la función
    (ahora se usa para el menú, con range(0,5)). El parámetro
    permitir_salir cambia el comportamiento del bucle: en False, un
    input vacío simplemente no matchea isdigit() y cae al mensaje de
    error, haciendo loop indefinido; en True, el input vacío se
    intercepta antes con el chequeo 'not user_input' y corta el bucle
    devolviendo False, que el código que llama puede usar como señal de
    "el usuario canceló". Importante: como False y 0 son indistinguibles
    en un 'if delet_num:', esta función no debería usarse con
    permitir_salir=True en un rango que incluya el 0 como opción válida.

    Args:
        start (int): límite inferior del rango, inclusive.
        stop (int): límite superior del rango, inclusive.
        input_message (str): texto que se muestra al pedir el input.
        permitir_salir (bool): si es True, dejar el input vacío corta el
            bucle devolviendo False en vez de seguir pidiendo.

    Returns:
        int | bool: el número ingresado si es válido; False solo si
            permitir_salir es True y el usuario dejó el campo vacío.
    """
    while True:
        user_input = input(COLOR_INPUT + f"{input_message} \n").strip()
        if permitir_salir and not user_input: #condicion de cierre del bucle, con false itera hasta que se ingresa algo valido
            return False
        if user_input.isdigit() and int(user_input) in range(start, stop+1):
            return int(user_input)   
        print(COLOR_ERROR + f"Por favor, ingrese una opcion valida (entre {start} y {stop}) \n")

def ingresar_validar_str(campo, actual=None):
    """Pide un texto y lo acepta solo si queda contenido tras normalizarlo.

    La normalización (.strip().lower()) ocurre antes de la validación,
    no después: un input de solo espacios (" ") se normaliza a "" y es
    rechazado igual que un input realmente vacío. No hay restricción
    sobre qué caracteres son válidos más allá de "no estar vacío".

    Si se pasa 'actual' (modo edición), dejar el input vacío devuelve
    ese valor actual en vez de rechazarlo.

    Args:
        campo (str): nombre del campo, usado solo para los mensajes al usuario.
        actual (str | None): valor vigente del campo; None en modo alta.

    Returns:
        str: el texto ingresado, en minúsculas y sin espacios en los extremos.
    """
    sufijo = f" [actual: {actual} | ENTER para mantener]" if actual is not None else ""
    while True:
        user_input = input(COLOR_INPUT + f"Ingrese {campo} del producto{sufijo} \n").strip().lower()
        if actual is not None and not user_input:
            return actual
        if user_input:
            return user_input
        print(COLOR_ERROR + f"Debe ingresar {campo}, vuelva a intentar \n")

def comprobar_repetido(nombre, excluir_id=None):
    """Chequea en la base si ya existe un producto con ese nombre.

    Antes recorría una lista en memoria con any(); ahora la búsqueda la
    hace SQLite (base_datos.existe_nombre), así no hace falta cargar
    todos los productos para saber si uno está repetido.

    Args:
        nombre (str): nombre a buscar, ya normalizado.
        excluir_id (int | None): id a ignorar (al modificar un producto,
            para que no choque consigo mismo).

    Returns:
        bool: True si ya existe (e imprime la advertencia), False si no.
    """
    if base_datos.existe_nombre(nombre, excluir_id):
        print(COLOR_ADVERTENCIA + f"El producto '{nombre.capitalize()}' ya se encuentra registrado, vuelva a intentar\n")
        return True
    return False

def ingresar_producto_existente(input_message):
    """Pide un ID y devuelve el producto correspondiente de la base.

    Reemplaza al viejo "validar contra range(1, len(lista)+1)": los IDs
    de una base de datos no son consecutivos (si se borra el 2, queda
    1, 3, 4...), así que la validación correcta es consultar si el ID
    existe, no compararlo contra un rango.

    El límite de 18 dígitos evita un OverflowError: SQLite solo maneja
    enteros de hasta 64 bits.

    Returns:
        dict | None: el producto encontrado, o None si el usuario canceló
            con un enter vacío.
    """
    while True:
        user_input = input(COLOR_INPUT + f"{input_message} \n").strip()
        if not user_input:
            return None
        if user_input.isdigit() and len(user_input) <= 18:
            producto = base_datos.obtener_producto(int(user_input))
            if producto:
                return producto
        print(COLOR_ERROR + "No existe un producto con ese ID, vuelva a intentar \n")
