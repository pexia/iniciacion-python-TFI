import base_datos
import logica
from presentacion import  COLOR_MENU
import validacion

def menu():
    """Muestra el menú principal y deriva cada opción a su función correspondiente.

    Ya no recibe una lista: como los datos viven en la base de datos
    (productos.db), cada función de logica.py la consulta directamente
    y los cambios persisten aunque se cierre el programa. El bucle
    while True solo termina con el 'break' del case 0; cualquier otra
    opción vuelve a mostrar el menú al terminar.
    """
    menu_str = COLOR_MENU + ("""
º*°*°*°*°*°*°*°*°*°*°*°*°*°*
*                          *
*   1. Agregar productos   *
*   2. Mostrar productos   *
*   3. Buscar productos    *
*   4. Modificar producto  *
*   5. Eliminar producto   *
*   0. Salir               *
*                          *
º*°*°*°*°*°*°*°*°*°*°*°*°*°*
""")

    while True:
        print(menu_str)
        user_opc = validacion.ingresar_num_validar_rango(0,5,"Ingrese la opcion deseada:")
        match user_opc:
            #opcion para finalizar 
            case 0:
                print("Programa finalizado")
                break
            case 1:
                logica.nuevo_item()
            case 2:
                logica.mostrar_lista()
            case 3:
                logica.buscar_producto()
            case 4:
                logica.modificar_producto()
            case 5:
                logica.eliminar_producto()

#Esto le dice a Python "ejecutá esto solo si este archivo es el que se corrió directamente,
# no si fue importado desde otro lado".
if __name__ == "__main__":
    base_datos.crear_tabla() #crea productos.db y la tabla la primera vez; las siguientes no hace nada
    menu()
