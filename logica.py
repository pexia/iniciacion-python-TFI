import validacion
from presentacion import COLOR_DELIMITADOR, COLOR_DATO, COLOR_EXITO, COLOR_ADVERTENCIA, COLOR_TITULO, COLOR_INPUT, formato_producto, header, delimiter
import datetime
def nuevo_item(product_list):
    """Da de alta productos en product_list hasta que el usuario corta con un enter vacío.

    Es un bucle de "carga continua": después de agregar un producto no
    vuelve al menú, sigue preguntando por el siguiente nombre. El único
    punto de salida es el 'if not name_input: break' al principio del
    loop; el resto de los pasos (categoría, precio) se piden siempre
    después de superar ese chequeo y el de comprobar_repetido, por lo
    que un nombre repetido hace 'continue' y salta directo a pedir un
    nombre nuevo, sin tocar categoría ni precio en ese intento. Modifica
    product_list in place (vía agregar_producto) y no retorna nada.

    Args:
        product_list (list): lista de productos que se va a modificar
            agregándole los productos nuevos.
    """
    print(COLOR_TITULO + "<<AGREGAR PRODUCTOS>>")
    print(delimiter())
    while True:
        #entradas y validaciones
        name_input = input(f"{COLOR_INPUT}Ingrese el nombre del producto | PRESIONE ENTER PARA VOLVER AL MENU \n").strip().lower()
        if not name_input: #finaliza la funcion si la entrada esta vacia
            break
        if validacion.comprobar_repetido(name_input,product_list,'name'): #reinicia el bucle si el nombre del producto esta repetido
            continue
        category_input = validacion.ingresar_validar_str('categoria')
        price_input = validacion.ingresar_validar_num_positivo('precio')
        #agrega producto e imprime en pantalla
        agregar_producto(name_input,category_input,price_input,product_list)
    
def agregar_producto(name,cate,price,lista):
    """Arma el diccionario de un producto y lo suma a la lista recibida.

    Es el único punto del programa donde se decide la forma del
    diccionario de producto (las keys 'name', 'category', 'price'); si
    en algún momento se agrega un campo nuevo al producto, es acá donde
    hay que tocar. lista.append() modifica la lista original in place
    (no crea una copia), por eso nuevo_item ve reflejado el cambio sin
    necesidad de reasignar nada.

    Args:
        name (str): nombre del producto, ya normalizado.
        cate (str): categoría del producto, ya normalizada.
        price (int): precio del producto, ya validado como entero positivo.
        lista (list): lista a la que se agrega el diccionario resultante.
    """
    creation_date = datetime.datetime.now()
    producto = {'name' : name,
                'category': cate,
                'price' : price,
                'date' : creation_date
                }
    lista.append(producto)
    print(COLOR_EXITO + f"Agregado: {formato_producto(producto)} \n")

def mostrar_lista(product_list):
    """Imprime todos los productos de la lista, numerados desde 1.

    enumerate() entrega índices desde 0, pero se imprime index+1 para
    que la numeración que ve el usuario empiece en 1; esa numeración es
    solo visual acá, no se usa para nada más dentro de esta función (a
    diferencia de eliminar_producto, donde ese +1/-1 sí es funcional).
    Si la lista está vacía, no llega a imprimir ni el header ni el
    delimiter, solo el aviso.

    Args:
        product_list (list): lista de productos a mostrar.
    """
    print(COLOR_TITULO + "<<LISTA DE PRODUCTOS>>")
    print("\n")
    if not product_list:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, agregue productos y vuelva a intentar \n")
    else:
        print(header())
        print(delimiter())
        for index, prod in enumerate(product_list):
            print(COLOR_DATO + f"{index+1:<2} {COLOR_DELIMITADOR}| {formato_producto(prod)}")

def buscar_producto(product_list):
    """Busca productos por coincidencia parcial de nombre, repitiendo la búsqueda hasta un enter vacío.

    El operador 'in' sobre strings hace matching por substring, no por
    igualdad: buscar "cam" encuentra tanto "campera" como "remera
    camuflada". Por eso el bucle interno recorre toda la lista sin
    cortar con break aunque ya haya encontrado una coincidencia — puede
    haber varias y se muestran todas. encontrado es una bandera que se
    resetea en cada vuelta del while externo (una por cada término
    buscado) y solo sirve para decidir si, al final de recorrer la
    lista completa, hay que avisar "no se encontraron coincidencias".
    A diferencia de nuevo_item, acá el header y el delimiter se
    reimprimen en cada búsqueda nueva, no una sola vez al entrar a la
    función.

    Args:
        product_list (list): lista de productos donde buscar.
    """
    if not product_list:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, agregue productos y vuelva a intentar \n")
    else:
        print(COLOR_TITULO + "<<BUSCAR PRODUCTOS>>  ")
        print(delimiter())
        while True:
            search = input(f"{COLOR_INPUT}Escriba el nombre del producto | PRESIONE ENTER PARA VOLVER AL MENU \n").strip().lower()
            if not search: #validacion, si esta vacio sale del bucle
                break
            encontrado = False
            print(header())
            print(delimiter())
            for index, prod in enumerate(product_list):
                if search in prod['name']:
                    print(f"{index+1:<2}) {formato_producto(prod)}")
                    encontrado = True
                #al no usar break y usar ''in'' el bucle continua aunque encuentre un resultado, mostrando todos los resultados que contenga la entrada
            if not encontrado:
                print(COLOR_ADVERTENCIA + ">> No se encontraron coincidencias \n")

def eliminar_producto(product_list):
    """Borra de product_list el producto cuyo número de orden indique el usuario.

    Delega toda la validación del número en ingresar_num_validar_rango,
    pasándole permitir_salir=True para poder cancelar con un enter
    vacío (que esa función devuelve como False). El rango válido es
    1 a len(product_list) porque la numeración que ve el usuario
    empieza en 1, pero product_list.pop() necesita un índice que
    empiece en 0 — por eso se le resta 1 (delet_num-1) justo antes de
    usarlo. El 'if delet_num:' funciona porque False es la única salida
    "no numérica" posible de ingresar_num_validar_rango en este
    contexto (el rango empieza en 1, nunca devuelve 0), así que no hay
    ambigüedad entre "cancelado" y "eligió la opción 0".

    Args:
        product_list (list): lista de productos de la que se eliminará un elemento.
    """
    if not product_list:
        print(COLOR_ADVERTENCIA + "La lista se encuentra vacia, no es posible eliminar productos \n")
    else:
        print(COLOR_TITULO + "<<ELIMINAR PRODUCTO>>  ")
        print(delimiter())
        delet_num = validacion.ingresar_num_validar_rango(1,len(product_list),"Ingrese el n° identificador del producto | PRESIONE ENTER PARA VOLVER AL MENU \n",permitir_salir=True)
        if delet_num:
            deleted = product_list.pop(delet_num-1)
            print(COLOR_EXITO + f"Producto eliminado: {formato_producto(deleted)}")
