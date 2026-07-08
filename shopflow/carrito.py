class Carrito:
    """
    Carrito de compras basado en una pila (LIFO): agregar productos
    apila, deshacer quita el último agregado (equivalente a Ctrl+Z).
    """

    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def deshacer(self):
        if not self.productos:
            raise ValueError("No hay productos en el carrito para deshacer.")
        return self.productos.pop()

    def contenido(self):
        return list(self.productos)

    def total(self):
        return sum(p.obtener_precio() for p in self.productos)