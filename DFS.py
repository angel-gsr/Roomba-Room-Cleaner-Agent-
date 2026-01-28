#Recorrido en profundidad (Depth First Search - DFS)

#esto es un grafo dirigido
grafo={
    'A': ['B', 'D', 'G'], #de A podemos ir a B, D, G
    'B': ['A', 'C', 'F'], # de B podemos ir a A, C, F
    'C': ['B', 'D', 'E'], # de C podemos ir a B, D, E
    'D': ['E'], # de D podemos ir a E
    'E': ['A', 'C'], # de E podemos ir a A, C
    'F': [], # de F no podemos ir a ningun lado
    "G": [] # de G no podemos ir a ningun lado
}

#esta es la representacion del grafo en forma de matriz de adyacencia

def dfs_iterativo(grafo, inicio): 
    #la version iterativa hace uso de la ED una pila
    #pila -> LIFO (last in, first out)
    # necesitamos una pila para guardar los nodos por visitar
    visitados = set() #nodos ya visitados
    recorridos = [] #nodos ya visitados

    pila = [inicio] #nodos por visitar    
    while pila: #mientras haya elementos en la pila
        nodo = pila.pop() #sacar el ultimo elemento agregado
        #hacer el resto del nodo actual

        if nodo in visitados:
            continue
        visitados.add(nodo)  
        recorridos.append(nodo) #marcar como visitado

        for v in reversed(grafo[nodo]): #para cada vecino del nodo actual #reverse(grafo[nodo]):
            if v not in visitados: #si no ha sido visitado
                #print (v)
                pila.append(v) #agregar a la pila para visitar despues

    return recorridos

print(dfs_iterativo(grafo, 'A'))