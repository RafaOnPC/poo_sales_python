from main import Producto, ProductoDigital

# Clase producto
laptop = Producto("Laptop", 1250)
print(type(laptop))
print(laptop.apli_desc(20))
print(Producto.validation_price(100))

# Clase producto digital
producto_digital = ProductoDigital("Curso udemy", 35.00, 500)
print(producto_digital.nombre)
print(producto_digital.tamanio_mb)