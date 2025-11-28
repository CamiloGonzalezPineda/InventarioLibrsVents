from datos import inventary
from persistenciacsv import guardar_productos_csv

print(f'{"TITLE":<25}{"AUTHOR":<20}{"CATEGORY":<20}{"PRICE":<20}{"STOCK":<20}')
for p in inventary: 
 print(f'{p["title"]:<25}{p["author"]:<20}{p["category"]:<20}{p["price"]:<20}{p["stok"]:<20}')


#----------------Registrar-------------------------
def register(inventary):# funcion de registrar
    title = str(input('Product Title:'))
    author = str(input('Author product: '))
    category = str(input('Category product: '))
    while True:
        try:
            price = float(input('Price product: '))
            if price < 0:
                raise ValueError
            break
        except ValueError:
         print('Ingrese valor valido')

    while True:
        try:     
            stok = int(input('Stock quantity: '))
            if stok < 0:
                raise ValueError
            break
        except ValueError:
            print('Ingrese valor valido')

    producto={ # Creamos un diccionario que guarda los valores ingresados por el usuario
        'title': title,
        'author': author,
        'category': category,
        'price': price,
        'stok': stok
    }

    inventary.append(producto)  # Agregamos el producto al inventario
    guardar_productos_csv(inventary) 
#----------------Actualizar-------------------------
def update(inventary):
    buscar= input('ENTER THE NAME OF THE PRODUCT TO UPDATE:')
    for producto in inventary: # recorremos el inventario para verificar que el producto exista
        if producto['title'] == buscar:
            print(f'PRODUCT FOUND: {producto}')
            """
            Creamos las variables que van a recivir los nuevos 
            datos para poder actualizar los productos. Las varibales que reciven numeros se 
            validaran la inserción
            de datos erroneos con while try/execep
            """
            new_title= input('ENTER NEW NAME: ')
            nuew_author = input('ENTER AUTHOR NEW: ')
            new_category = input('ENTER NEW CATEGORY:')
            while True:
                try:
                    new_price = int(input('ENTER NEW PRICE:'))
                    if new_price <= 0:
                        raise ValueError
                    break
                except ValueError:
                    print('ERROR INGRESA DATO VALIDO')
            while True:
                try:
                    new_stok = int(input('NEW STOCK ARRIVED: '))
                    if new_stok <= 0:
                     raise ValueError
                    break
                except ValueError:
                    print('ERROR INGRESA DATO VALIDO')

            if new_title:
                producto['title'] = new_title
            if nuew_author:
                producto['author'] = nuew_author
            if new_category:
                producto['category'] = new_category
            if new_price:
                producto['price'] = float(new_price)
            if new_stok:
                producto['stok'] = float(new_stok)


            guardar_productos_csv(inventary)  
            print('producto actualizado')
            return
        
            
    print('PRODUCTO NO ENCONTRADO')
#---------------------ELIMINAR-----------------------------

"""
En esta función recorremos con for para poder enconrtar 
el producto que coincidacon el nombre que se ingreso 
y poder verificar que exia
para poder eliminarlo.
"""
def delete(inventary):
    buscar = input('INGRESE EL NOMBRE DEL PRODUCTO A ELIMINAR: ') 
    for producto in inventary:
        if producto["title"] == buscar:
            print(f'PRODUCTO ENCONTRADO {producto}')
            print('DESEA ELIMINAR EL PRODUCTO?')
            respuesta = input('INGRESE SI O NO').lower()
            if respuesta == "si":
                inventary.remove(producto)
                guardar_productos_csv(inventary)
                print('producto eliminado')
                return
            elif respuesta == "no":
                print('SE CANCELO LA ACCIÓN')
                return

    print('PRODUCTO NO ENCONTRADO: ')    


#---------------------LEER------------------------------
def read(inventary): # funcion que nos muestra el inventario
    if not inventary:
        print('-------------NO HAY PRODUCTOS----------------')
        return
    azul ='\033[34m' # variable que da color
    cieraz ='\033[0m'# variable que cierra el color para evitar que se propague
    print(f'{azul}{"TITLE":<25}{"AUTHOR":<20}{"CATEGORY":<20}{"PRICE":<20}{"STOK":<20}{cieraz}') # imprimir encabezado
    print(f'-' * 120)
    for p in inventary: # Recorremos el inventario para imprimirlo
     verde ='\033[32m'
     cierre ='\033[0m'
     print(f"{p['title']:<25} {p['author']:<20} {p['category']:<20} {verde}{p['price']:<20}{cierre} {p['stok']:<20}") # imprimos el inventario
     print(f'-' * 120)

