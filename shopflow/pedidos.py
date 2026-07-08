from collections import deque


class ColaPedidos:
    """
    Cola de pedidos FIFO: el primer pedido en llegar es el primero en
    procesarse. Usa deque para que encolar/desencolar sea O(1) real
    (a diferencia de list.pop(0), que es O(n)).
    """

    def __init__(self):
        self.pedidos = deque()

    def nuevo_pedido(self, pedido):
        self.pedidos.append(pedido)

    def procesar_siguiente_pedido(self):
        if not self.pedidos:
            raise ValueError("No hay pedidos en la cola para procesar.")
        pedido = self.pedidos.popleft()
        return pedido

    def pendientes(self):
        return len(self.pedidos)