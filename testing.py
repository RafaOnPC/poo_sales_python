from ventas import Venta, VentaOnline

# dataset de ejemplo
ventas = [
    Venta("Iphone", 2500, 2),
    Venta("Samsung", 1900, 1),
    VentaOnline("Curso python", 100, 3, "web")
]

#procesamiento ...

total_ventas = 0

for v in ventas:
    print(v)
    total_ventas += v.total_con_igv()

print("\nTotal general: ", total_ventas)

# Objeto - lista - diccionario - dataframe
import pandas as pd

# list comprehension -> [lo que quiero guardar(x*2) for x in range(10) if condicion]

lista = [{
    "producto": v.producto,
    "cantidad": v.cantidad,
    "total": v.total_con_igv()
} for v in ventas]


print(lista)

df_ventas = pd.DataFrame(lista)

print(df_ventas)