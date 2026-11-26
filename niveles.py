
# Importar la cola
from collections import deque

# Crear la clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# Recorrido por niveles
def PorNiveles(raiz):
    if raiz is None:
        return

    cola = deque()
    cola.append(raiz)

    while cola:
        nodo = cola.popleft()

        print(nodo.valor, end=", ")

        if nodo.izquierdo is not None:
            cola.append(nodo.izquierdo)

        if nodo.derecho is not None:
            cola.append(nodo.derecho)


# Crear el arbol binario
raiz = Nodo(50)

raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)

raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)

raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)


# Mostrar resultado
print("Recorrido por niveles:")
PorNiveles(raiz)
