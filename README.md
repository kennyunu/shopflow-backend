# Python E-commerce Backend

Backend modular para tiendas online, construido en Python puro (sin
frameworks ni dependencias externas pesadas). Cuatro componentes que
resuelven problemas reales de una tienda, cada uno usando la estructura
de datos correcta para el trabajo -- no la más simple, la más adecuada.

## Módulos incluidos

| Módulo | Qué resuelve | Estructura usada |
|---|---|---|
| `catalogo.py` | Búsqueda de productos instantánea, sin importar el tamaño del catálogo | Hash table (dict indexado por id) |
| `carrito.py` | Carrito de compras con función de deshacer (undo) | Pila (LIFO) |
| `pedidos.py` | Procesamiento de pedidos justo, por orden de llegada | Cola (FIFO, `deque`) |
| `historial_pedidos.py` | Historial de pedidos por cliente, inserción instantánea | Linked list |
| `categorias.py` | Categorías y subcategorías navegables | Árbol + recursividad |

## ¿Por qué importa la estructura de datos, no solo que "funcione"?

- **Catálogo:** buscar un producto por id en una lista normal se vuelve
  más lento mientras más productos tenga la tienda (búsqueda lineal, O(n)).
  Indexado por hash table, la búsqueda tarda lo mismo sin importar si hay
  10 o 10 millones de productos (O(1) promedio).
- **Carrito:** deshacer la última acción es una operación natural de pila
  -- no hay que buscar nada, solo quitar lo último que se agregó.
- **Pedidos:** una cola garantiza que el primer cliente en pedir sea el
  primero en ser atendido. Con cualquier otra estructura, un cliente
  podría quedar esperando indefinidamente mientras llegan pedidos nuevos.
- **Historial:** insertar el pedido más reciente al inicio no debería
  requerir mover todo el historial existente -- una linked list lo hace
  sin tocar nada de lo que ya había.
- **Categorías:** una jerarquía real (categorías con subcategorías, estas
  con las suyas) necesita un árbol, no una lista plana.

## Ejemplo de uso

```python
from shopflow.producto import Producto
from shopflow.catalogo import Catalogo
from shopflow.carrito import Carrito

catalogo = Catalogo()
mouse = Producto(1, "Mouse", 50, 45000)
catalogo.agregar(mouse)

carrito = Carrito()
carrito.agregar_producto(mouse)
print(carrito.total())  # 45000
```

## Salida real del demo (`demo.py`)

```
=== CATÁLOGO ===
Buscar por id 2: Producto('Teclado', id=2)
Buscar por nombre 'Monitor': [Producto('Monitor', id=3)]

=== CARRITO ===
Contenido del carrito: [Producto('Mouse', id=1), Producto('Teclado', id=2)]
Total: 135000

=== COLA DE PEDIDOS ===
Procesando: Producto('Mouse', id=1)
Procesando: Producto('Teclado', id=2)
Pendientes en cola: 1

=== HISTORIAL DE PEDIDOS ===
Historial (más reciente primero): [Producto('Monitor', id=3), Producto('Teclado', id=2), Producto('Mouse', id=1)]

=== CATEGORÍAS ===
Subcategorías de Electrónica: ['Electrónica', 'Computadores', 'Periféricos', 'Celulares']
Ruta hasta Periféricos: Electrónica > Computadores > Periféricos
```

## Estructura del proyecto

```
shopflow-backend/
├── README.md
├── demo.py
└── shopflow/
    ├── __init__.py
    ├── producto.py
    ├── catalogo.py
    ├── carrito.py
    ├── pedidos.py
    ├── historial_pedidos.py
    └── categorias.py
```

## Cómo correr el demo

```bash
python3 demo.py
```

## Servicio relacionado

Este backend se complementa con un [motor de recomendaciones](https://github.com/kennyunu/motor-recomendaciones)
basado en co-compra (grafo ponderado + BFS), disponible como servicio
independiente o como extra sobre este mismo paquete.

## Posibles extensiones

- Persistencia real (SQLite/PostgreSQL) en vez de memoria.
- Exponer los módulos como API REST (Flask/FastAPI).
- Autenticación y registro de usuarios.
- Paginación en catálogo y filtros por categoría combinados.