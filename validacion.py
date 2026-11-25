#INGRESOS Y VALIDACIONES
from presentacion import COLOR_ERROR, COLOR_ADVERTENCIA, COLOR_INPUT

def ingresar_validar_num_positivo(campo):
    """Pide un input por teclado y lo acepta solo si es un entero positivo.

    La validación se hace en dos pasos encadenados con 'and': primero
    user_input.isdigit() descarta cualquier string que no sea una
    secuencia de dígitos (negativos, decimales, texto, vacío), y recién
    si eso es True se evalúa int(user_input) > 0, que descarta el caso
    particular "0". El bucle while True no tiene condición de corte
    propia: la única forma de salir es con el return dentro del if,
    por lo que la función jamás termina sin haber conseguido un valor
    válido (no hay opción de cancelar).

    Args:
        campo (str): nombre del campo, usado solo para armar los mensajes
            que ve el usuario (no afecta la validación).

    Returns:
        int: el número ingresado, ya convertido desde el string crudo del input.
    """
    while True:
        user_input = input(COLOR_INPUT + f"Ingrese {campo} del producto \n").strip()
        if user_input.isdigit() and int(user_input) > 0:
            return int(user_input)
        print(COLOR_ERROR + f"El valor ingresado para {campo} no es valido, ingrese un numero mayor a 0 \n")

def ingresar_num_validar_rango(start,stop,input_message,permitir_salir = False):
    """Pide un entero y lo valida contra un rango cerrado [start, stop].

    Es una versión parametrizable de ingresar_validar_num_positivo: en
    vez de un piso fijo en 0, el rango lo define quien llama a la función
    (por eso sirve tanto para el menú, con range(0,5), como para elegir
    un índice a borrar, con range(1, len(lista)+1)). El parámetro
    permitir_salir cambia el comportamiento del bucle: en False, un
    input vacío simplemente no matchea isdigit() y cae al mensaje de
    error, haciendo loop indefinido; en True, el input vacío se
    intercepta antes con el chequeo 'not user_input' y corta el bucle
    devolviendo False, que el código que llama puede usar como señal de
    "el usuario canceló". Importante: como False y 0 son indistinguibles
    en un 'if delet_num:', esta función no debería usarse con
    permitir_salir=True en un rango que incluya el 0 como opción válida,
    porque un 0 válido y una cancelación se verían iguales para quien
    llama.

    Args:
        start (int): límite inferior del rango, inclusive.
        stop (int): límite superior del rango, inclusive (se le suma 1
            internamente para que range() lo incluya).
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

def ingresar_validar_str(campo):
    """Pide un texto y lo acepta solo si queda contenido tras normalizarlo.

    La normalización (.strip().lower()) ocurre antes de la validación,
    no después: esto significa que un input de solo espacios (" ") se
    normaliza a "" y es rechazado igual que un input realmente vacío,
    aunque a simple vista el usuario haya "escrito algo". No hay
    restricción sobre qué caracteres son válidos más allá de "no estar
    vacío", así que números, símbolos o una sola letra pasan la
    validación sin problema.

    Args:
        campo (str): nombre del campo, usado solo para los mensajes al usuario.

    Returns:
        str: el texto ingresado, en minúsculas y sin espacios en los extremos.
    """
    while True:
        user_input = input(COLOR_INPUT + f"Ingrese {campo} del producto \n").strip().lower()
        if user_input:
            return user_input
        print(COLOR_ERROR + f"Debe ingresar {campo}, vuelva a intentar \n")

def comprobar_repetido(value,target_list,key):
    """Chequea si algún diccionario de la lista ya tiene ese valor en esa key.

    Usa any() con una expresión generadora en vez de un bucle for con
    bandera: any() recorre target_list evaluando prod[key] == value para
    cada prod, y corta en cuanto encuentra el primer True, sin necesidad
    de revisar el resto de la lista. Si target_list está vacía, any()
    sobre un generador vacío da False por definición, así que la función
    nunca falla por lista vacía. Nótese que esta función no es exclusiva
    de "nombres de producto": al recibir key como parámetro, serviría
    para chequear duplicados sobre cualquier clave del diccionario, no
    solo 'name'.

    Args:
        value: el valor a buscar.
        target_list (list): lista de diccionarios donde buscar.
        key: la clave del diccionario cuyo valor se compara contra value.

    Returns:
        bool: True si ya existe un elemento con ese valor en esa key,
            False si la lista está vacía o ninguno coincide.
    """
    if any(prod[key] == value for prod in target_list): #any reemplaza la iteracion, True si algun prod en la lista cumple con la condicion
            print(COLOR_ADVERTENCIA + f"El producto '{value.capitalize()}' ya se encuentra registrado, vuelva a intentar\n")
            return True
    else:
        return False