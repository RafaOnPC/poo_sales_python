class Venta:

    # Atributo de clase
    IGV = 0.18

    # constructor
    def __init__(self, producto, precio, cantidad):
        self.producto = producto
        self._precio = precio
        self.cantidad = cantidad

    # metodo de instancia
    def total_sin_igv(self):
        return self._precio * self.cantidad
    
    def total_con_igv(self):
        return self.total_sin_igv() * (1 + Venta.IGV)
    
    # encapsulacion
    def get_precio(self):
        return self._precio
    
    @staticmethod
    def validar_precio(precio):
        return precio > 0
    
    def set_precio(self, nuevo_precio):
        if Venta.validar_precio(nuevo_precio):
            self._precio = nuevo_precio
        else:
            print("Precio invalido")

    # metodo especial
    def __str__(self):
        return f"{self.producto} | Precio: {self._precio} | Cantidad: {self.cantidad}"


# Herencia: venta online (ejemplo real de negocio)
class VentaOnline(Venta):

    def __init__(self, producto, precio, cantidad, canal):
        super().__init__(producto, precio, cantidad)
        self.canal = canal

    # Polimorfismo
    def total_con_igv(self):
        # Ejemplo: ventas online con descuento del 5% -> aplicacion de igv(+), con descuento del 5(-)
        total = super().total_con_igv()
        return total * 0.95

    def __str__(self):
        return f"{self.producto} | Canal: {self.canal} | Total: {self.total_con_igv():.2f}"