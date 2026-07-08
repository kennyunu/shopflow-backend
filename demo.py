from shopflow.producto import Producto
from shopflow.catalogo import Catalogo
from shopflow.carrito import Carrito
from shopflow.pedidos import ColaPedidos
from shopflow.historial_pedidos import HistorialPedidos
from shopflow.categorias import ArbolCategorias

# --- 1. Catálogo ---
print("=== CATÁLOGO ===")
catalogo = Catalogo()
mouse = Producto(1, "Mouse", 50, 45000)
teclado = Producto(2, "Teclado", 30, 90000)
monitor = Producto(3, "Monitor", 10, 650000)

for p in (mouse, teclado, monitor):
    catalogo.agregar(p)

print("Buscar por id 2:", catalogo.buscar_por_id(2))
print("Buscar por nombre 'Monitor':", catalogo.buscar_por_nombre("Monitor"))

# --- 2. Carrito ---
print("\n=== CARRITO ===")
carrito = Carrito()
carrito.agregar_producto(mouse)
carrito.agregar_producto(teclado)
carrito.agregar_producto(monitor)
carrito.deshacer()  # quita el monitor
print("Contenido del carrito:", carrito.contenido())
print("Total:", carrito.total())

# --- 3. Cola de pedidos ---
print("\n=== COLA DE PEDIDOS ===")
cola = ColaPedidos()
cola.nuevo_pedido(mouse)
cola.nuevo_pedido(teclado)
cola.nuevo_pedido(monitor)
print("Procesando:", cola.procesar_siguiente_pedido())
print("Procesando:", cola.procesar_siguiente_pedido())
print("Pendientes en cola:", cola.pendientes())

# --- 4. Historial de pedidos ---
print("\n=== HISTORIAL DE PEDIDOS ===")
historial = HistorialPedidos()
for p in (mouse, teclado, monitor):
    historial.insertar_al_inicio(p)
print("Historial (más reciente primero):", historial.recorrer())

# --- 5. Árbol de categorías ---
print("\n=== CATEGORÍAS ===")
arbol = ArbolCategorias("Electrónica")
arbol.agregar_categoria("Electrónica", "Computadores")
arbol.agregar_categoria("Electrónica", "Celulares")
arbol.agregar_categoria("Computadores", "Periféricos")

print("Subcategorías de Electrónica:", arbol.listar_subcategorias("Electrónica"))
print("Ruta hasta Periféricos:", arbol.encontrar_ruta("Periféricos"))