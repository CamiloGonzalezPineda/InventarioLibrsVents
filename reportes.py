from datos import sales, inventary
from collections import Counter
 
def top_product(n=3): # creamos la funcion para ver el top 3 de los preoductos 
    if not sales:
        print("No sales recorded.")# no hay registro
        return
    # Contamos cuántas veces aparece cada producto en la lista de ventas
    contador = Counter(v["product"] for v in sales)
    print("Bestselling products:")#productos más vendidos
    print(f"{'TITLE':<15} {'POSITION':<15}")
    for prod, cant in contador.most_common(n): # es un metodo de counter que imprime los n mas vendidos y los organiza en forma decendente y lo almacena en esas varibles                                        #temporales produt y cantidad
            print(f"{prod:<15} {cant:<15}")

def sales_by_author():# ventas por Author
    resumen = {} # Aquí guardamos, autor y cantidad total vendida
    for v in sales: # reecorremos cada venta
        author = next((p["author"] for p in inventary if p["title"] == v["product"]), None)
        if author: # Solo acumulo ventas cuando encuentro el autor, si no hay productos en el inventario lo ignoro
            resumen[author] = resumen.get(author, 0) + v["amount"] # del dicionario traeme el aotor y le suma 
            #la cantidad y los orgaaniza de manera decendente es ehace todo el proceso
    print("Sales by Author:") # ventas por marca
    print(f"{'AUTHOR':<15} {'CANTIDAD':<15}")
    for author, cantidad in resumen.items():
        print(f"{author:<15}{cantidad:<15}")
        

