class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class HistorialPedidos:
    """
    Historial de pedidos de un cliente, implementado como linked list
    simple. El pedido más reciente siempre queda al inicio (O(1)),
    sin mover ningún elemento existente -- a diferencia de insertar
    al inicio de una lista normal, que es O(n).
    """

    def __init__(self):
        self.cabeza = None

    def insertar_al_inicio(self, pedido):
        nuevo_nodo = Nodo(pedido)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo

    def eliminar_por_id(self, id):
        if self.cabeza is None:
            raise ValueError("El historial está vacío, no se puede eliminar ningún pedido.")

        if self.cabeza.dato.obtener_id() == id:
            self.cabeza = self.cabeza.siguiente
            return

        nodo_actual = self.cabeza
        while nodo_actual.siguiente is not None:
            if nodo_actual.siguiente.dato.obtener_id() == id:
                nodo_actual.siguiente = nodo_actual.siguiente.siguiente
                return
            nodo_actual = nodo_actual.siguiente

    def recorrer(self):
        """Devuelve la lista de pedidos del más reciente al más antiguo."""
        resultado = []
        nodo_actual = self.cabeza
        while nodo_actual is not None:
            resultado.append(nodo_actual.dato)
            nodo_actual = nodo_actual.siguiente
        return resultado