class Catalogo:
    """
    Catálogo de productos indexado por id (hash table -> acceso O(1)
    sin importar cuántos productos tenga la tienda).
    """

    def __init__(self):
        self.productos_por_id = {}

    def agregar(self, producto):
        self.productos_por_id[producto.obtener_id()] = producto

    def eliminar_por_id(self, id):
        if id in self.productos_por_id:
            del self.productos_por_id[id]

    def buscar_por_id(self, id):
        """O(1) promedio: acceso directo vía hash table."""
        return self.productos_por_id.get(id)

    def buscar_por_nombre(self, nombre):
        """O(n): el nombre no está indexado, requiere recorrer el catálogo."""
        return [
            producto
            for producto in self.productos_por_id.values()
            if producto.obtener_nombre() == nombre
        ]

    def todos(self):
        return list(self.productos_por_id.values())