class NodoCategoria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hijos = []


class ArbolCategorias:
    """
    Árbol de categorías navegable. Toda operación parte siempre de
    self.raiz -- ningún nodo individual expone métodos de búsqueda o
    inserción, para evitar operar el árbol desde un punto que no sea
    la raíz real.
    """

    def __init__(self, nombre_raiz):
        self.raiz = NodoCategoria(nombre_raiz)

    def buscar_nodo(self, nodo, nombre_buscado):
        if nodo.nombre == nombre_buscado:
            return nodo
        for hijo in nodo.hijos:
            resultado = self.buscar_nodo(hijo, nombre_buscado)
            if resultado:
                return resultado
        return None

    def agregar_categoria(self, padre_nombre, nueva_categoria):
        padre = self.buscar_nodo(self.raiz, padre_nombre)
        if padre is None:
            raise ValueError(f"No se encontró la categoría padre: {padre_nombre}")
        padre.hijos.append(NodoCategoria(nueva_categoria))

    def listar_subcategorias(self, nombre_categoria):
        nodo = self.buscar_nodo(self.raiz, nombre_categoria)
        if nodo is None:
            raise ValueError(f"Categoría no encontrada: {nombre_categoria}")
        resultado = []
        self._recolectar_recursivo(nodo, resultado)
        return resultado

    def _recolectar_recursivo(self, nodo, resultado):
        resultado.append(nodo.nombre)
        for hijo in nodo.hijos:
            self._recolectar_recursivo(hijo, resultado)

    def encontrar_ruta(self, categoria_nombre):
        resultado = self._buscar_ruta(self.raiz, categoria_nombre, self.raiz.nombre)
        if resultado is None:
            raise ValueError(f"No se encontró la categoría: {categoria_nombre}")
        return resultado

    def _buscar_ruta(self, nodo, nombre_buscado, camino_actual):
        if nodo.nombre == nombre_buscado:
            return camino_actual
        for hijo in nodo.hijos:
            resultado = self._buscar_ruta(hijo, nombre_buscado, camino_actual + " > " + hijo.nombre)
            if resultado:
                return resultado
        return None