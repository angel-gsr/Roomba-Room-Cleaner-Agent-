#Recorrido por Amplitud (Breadth First Search - BFS)

from collections import deque

grafo2={
    'A': ['B', 'D', 'G'], #de A podemos ir a B, D, G
    'B': ['A', 'C', 'F'], # de B podemos ir a A, C, F
    'C': ['B', 'D', 'E'], # de C podemos ir a B, D, E
    'D': ['E'], # de D podemos ir a E
    'E': ['A', 'C'], # de E podemos ir a A, C
    'F': [], # de F no podemos ir a ningun lado
    "G": [] # de G no podemos ir a ningun lado
}

grafo={
    "A": [],
    "B": ["F"],
    "C": ["E"],
    "D": ["B", "C"],
    "E": ["F"],
    "F": ["A", "D", "G"],
    "G": []
}

#insercion = push - eliminacion = pop

def bfs(grafo, inicio): #u es el actual y v los vecinos (adyacentes)
    visitados = set() #nodos ya visitados
    recorrido = [] #nodos ya visitados

    cola = deque([inicio]) #nodos por visitar ,
    #esta estructura maneja insersion y eliminacion en ambas partes (inicio y fin) izquierda y derecha


    while cola: #mientras haya elementos en la estructura de datos

        u = cola.popleft() #sacar el primer elemento agregado, siempre desapilamos a la izquierda
        #si fuera pila, tendriamos que desapilar a la derecha


        #hacer el resto del nodo actual
        recorrido.append(u) #añadimos el elemento que salio de la ED

        for v in grafo[u]: #para cada vecino del nodo actual (u)
            if v not in visitados: #si no ha sido visitado, 
                visitados.add(v)
                cola.append(v) #agregar a la cola para visitar despues

    return recorrido   

print(bfs(grafo, "A"))