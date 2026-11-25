import logica
from presentacion import  COLOR_MENU
import validacion

def menu(mi_lista_productos):
    """Muestra el menú principal y deriva cada opción a su función correspondiente.

    mi_lista_productos se recibe una sola vez acá y se pasa por
    referencia a cada función de las opciones (nuevo_item,
    mostrar_lista, etc.): como las listas son mutables en Python, todas
    esas funciones modifican el mismo objeto en memoria, no una copia,
    por lo que los cambios persisten entre una opción de menú y la
    siguiente sin necesidad de devolver ni reasignar nada. El bucle
    while True solo termina con el 'break' del case 0; cualquier otra
    opción vuelve a mostrar el menú al terminar.

    Args:
        mi_lista_productos (list): lista de productos sobre la que operan
            todas las opciones del menú.
    """
    menu_str = COLOR_MENU + ("""
º*°*°*°*°*°*°*°*°*°*°*°*°*°*
*                          *
*   1. Agregar productos   *
*   2. Mostrar productos   *
*   3. Buscar productos    *
*   4. Eliminar producto   *
*   0. Salir               *
*                          *
º*°*°*°*°*°*°*°*°*°*°*°*°*°*
""")

    while True:
        print(menu_str)
        user_opc = validacion.ingresar_num_validar_rango(0,4,"Ingrese la opcion deseada:")
        match user_opc:
            #opcion para finalizar 
            case 0:
                print("Programa finalizado")
                break
            case 1:
                logica.nuevo_item(mi_lista_productos)
            case 2:
                logica.mostrar_lista(mi_lista_productos)
            case 3:
                logica.buscar_producto(mi_lista_productos)
            case 4:
                logica.eliminar_producto(mi_lista_productos)

#Esto le dice a Python "ejecutá esto solo si este archivo es el que se corrió directamente,
# no si fue importado desde otro lado".
if __name__ == "__main__":
    try:
        archivo = open("datos.txt", "r")
    except FileNotFoundError:
        archivo = open("datos.txt", "w")
    for linea in archivo:
        print(linea)
    archivo.close()
    
    ejemplo_lista = []
    menu(ejemplo_lista)
