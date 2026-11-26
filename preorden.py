#Crear la clase Nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

#recorrido preorden 
def Preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=",")
        Preorden(nodo.izquierdo)
        Preorden(nodo.derecho)

#crear el arbol binario
raiz = Nodo(50)
raiz.izquierdo = Nodo(30)
raiz.derecho = Nodo(70)

raiz.izquierdo.izquierdo = Nodo(20)
raiz.izquierdo.derecho = Nodo(40)

raiz.derecho.izquierdo = Nodo(60)
raiz.derecho.derecho = Nodo(80)

#mostrar el resultado
print("Recorrido Preorden:")
Preorden(raiz)