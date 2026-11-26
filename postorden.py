
# Crear la clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


# Recorrido Postorden
def Postorden(nodo):
    if nodo is not None:
        Postorden(nodo.izquierdo)
        Postorden(nodo.derecho)
        print(nodo.valor, end=", ")


# Crear el arbol binario
raiz = Nodo(50)

raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)

raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)

raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)


# Mostrar resultado
print("Recorrido Postorden:")
Postorden(raiz)
