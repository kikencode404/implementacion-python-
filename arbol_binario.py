
# Clase para crear los nodos del arbol
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# Recorrido Preorden
def Preorden(nodo):
    if nodo is not None:
        return ([nodo.valor] +
                Preorden(nodo.izquierdo) +
                Preorden(nodo.derecho))
    return []


# Recorrido Inorden
def Inorden(nodo):
    if nodo is not None:
        return (Inorden(nodo.izquierdo) +
                [nodo.valor] +
                Inorden(nodo.derecho))
    return []


# Recorrido Postorden
def Postorden(nodo):
    if nodo is not None:
        return (Postorden(nodo.izquierdo) +
                Postorden(nodo.derecho) +
                [nodo.valor])
    return []


# Buscar un valor en el arbol
def Buscar(nodo, valor):
    if nodo is None:
        return False

    if nodo.valor == valor:
        return True

    if valor < nodo.valor:
        return Buscar(nodo.izquierdo, valor)

    return Buscar(nodo.derecho, valor)


# Eliminar un nodo del arbol
def Eliminar(nodo, valor):
    if nodo is None:
        return None

    if valor < nodo.valor:
        nodo.izquierdo = Eliminar(nodo.izquierdo, valor)

    elif valor > nodo.valor:
        nodo.derecho = Eliminar(nodo.derecho, valor)

    else:
        # Si no tiene hijo izquierdo
        if nodo.izquierdo is None:
            return nodo.derecho

        # Si no tiene hijo derecho
        if nodo.derecho is None:
            return nodo.izquierdo

    return nodo


# Crear el arbol binario de busqueda
raiz = Nodo(50)

raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)

raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)

raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)


# Mostrar los recorridos
print("Preorden:", *Preorden(raiz))
print("Inorden:", *Inorden(raiz))
print("Postorden:", *Postorden(raiz))


# Buscar valores
print("Buscar 60:", Buscar(raiz, 60))
print("Buscar 90:", Buscar(raiz, 90))


# Eliminar el numero 20
raiz = Eliminar(raiz, 20)


# Mostrar Inorden despues de eliminar
print("Inorden despues de eliminar 20:", *Inorden(raiz))
