from datos import inventary, sales

def registrar_venta():
    custumer = input("Name custumer ")
    tipe_custumer = input("Tipe custumer: ")
    product = input("Product sold ")#producto vendido
    while True:
        try:
            amount = int(input("Amount: ")) # cantidad
            if amount <= 0:
             raise ValueError
            break
        except ValueError:    
            print('ERROR VUELVE A INGRESAR AMOUNT')
    while True:
        try:   
            discount = float(input("discount (%): "))
            if discount < 0:
             raise ValueError
            break
        except ValueError:
            print('ERROR VUELVE A INGRESAR DISCOUNT')    

    prod = next((p for p in inventary if p["title"].lower() == product.lower()), None) # no evalúa ni guarda todos los elementos; solo evalúa hasta encontrar lo que necesita.
    if not prod:
        print("Product not found") # producto no encontrado
        return
    if amount > prod["stok"]:
        print("Stock insuficiente.")
        return

    total = prod["price"] * amount # operacion que calcula el total
    total_neto = total - (total * discount / 100) # operacion para calcular el total despues del descuento
    sales.append({
        "custumer": custumer,
        "tipe_custumer": tipe_custumer,
        "product": product,
        "amount": amount,
        "discount": discount,
        "total": total_neto
    })
    prod["stok"] -= amount  # Resta la cantidad vendida del stok disponible
    print("Sale registered correctly.") 

def mostrar_ventas():
    if not sales:
        print("No sales were recorded.")# No hay ventas registradas.
        return
    print(f'{"CUSTOMER":<20}{"TIPE":<15}{"PRODUCT":<25}{"AMOUNT":<10}{"DISCOUNT":<10}{"TOTAL":<15}') # Imprimomos el encabezado
    print("-"*100)
    for v in sales: # recoremos e imprimimos
        print(f'{v["custumer"]:<20}{v["tipe_custumer"]:<15}{v["product"]:<25}{v["amount"]:<10}{v["discount"]:<10}{v["total"]:<15}')



