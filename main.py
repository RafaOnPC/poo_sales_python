# Creacion de clase producto
class Producto:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def apli_desc(self, porcentaje):
        desc = (self.precio * porcentaje)/100
        importe = self.precio - desc
        return importe
    
    @staticmethod
    def validation_price(precio):
        return precio > 0

# Creacion de clase Producto    
class ProductoDigital(Producto):

    def __init__(self, nombre, precio, tamanio_mb):
        super().__init__(nombre, precio)
        self.tamanio_mb = tamanio_mb
