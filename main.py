# Importamos las funciones que vamos a necesitar para ejecutar el inventario
from crud import register , update , delete , read
from ventas import registrar_venta , mostrar_ventas
from reportes import top_product , sales_by_author
from datos import inventary

def menu(): # Imprimos el menu 
    while True:
        print('1.REGISTER INVENTARY: ')
        print('2.LOOK INVENTARY: ')
        print('3.UPDATE INVENTARY: ')
        print('4.DELETE PRODUCT: ')
        print('5.REGISTER PRODUCT SHOP: ')
        print('6.LOOK FOR REGISTER SHOP: ')
        print('7. STATISTICS ')
        print('8. GO OUT')
        opcion = int(input('ENTER OPTION:'))
        """
        Se llaman todas las funsiónes para poder
        ejecutar los procesos del inventario
        hacemos las alidaciones respectivas para evitar numeros negativos y mayores a 9
        """
        if opcion > 9 or opcion < 0:
            print('invalid option')
        if opcion == 1:
            register(inventary)
        elif opcion == 2:
            read(inventary)
        elif opcion == 3:
             update(inventary)
        elif opcion == 4:
            delete(inventary)
        elif opcion == 5:
             registrar_venta()
        elif opcion == 6:
             mostrar_ventas()
        elif opcion == 7:
             top_product()
             sales_by_author() # ventas por marca
        

        elif opcion == 8:
             print('---------HASTA LA PROXIMA--------')
             
             break    
        else:      
            print('OPCION NO VALIDAD')
 
if __name__ == "__main__": # Evita que se ejecute la función en otras partes del codigo cuando se es imporatada
 menu()


