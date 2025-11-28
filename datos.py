from persistenciacsv import cargar_productos_csv, guardar_productos_csv
import os
datosini= [
        {"title": "Amar y vivir", "author": "Pedro", "category": "Romance", "price": 24000, "stok": 12},
        {"title": "Soledad", "author": "Santiago", "category": "Nostalgia", "price": 18000, "stok": 20},
        {"title": "Vida", "author": "Laura", "category": "Experiencias", "price": 32000, "stok": 8},
        {"title": "Amores", "author": "Soledad", "category": "Drama", "price": 25000, "stok": 30},
        {"title": "Cien años de soledad", "author": "Gabriel garcias", "category": "Drama", "price": 45000, "stok": 50}
    ]
inventary = cargar_productos_csv()

ARCHIVO = "productos.csv"

if os.path.exists(ARCHIVO):
    inventary = cargar_productos_csv()
else:
    inventary = datosini.copy()
    guardar_productos_csv(inventary)
sales=[] 

