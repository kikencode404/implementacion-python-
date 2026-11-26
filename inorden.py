#Crear la clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

#recorrido inorden
def Inorden (nodo):
    if nodo is not None:
        Inorden(nodo.izquierdo)
        print(nodo.valor, end=",")
        Inorden(nodo.derecho)

#crear el arbol binario
raiz = Nodo(50)

raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)

raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)

raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)

#mostrar resultado
print("Recorrido inorden")
Inorden(raiz)