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