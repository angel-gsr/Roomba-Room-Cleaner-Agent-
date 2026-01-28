#version basica de agente inteligente

#un agente inteligente es una entidad que percibe su entorno a través de sensores y actúa sobre ese entorno mediante actuadores para lograr ciertos objetivos o metas.

#un agente inteligente necesita sensar (percibir) y actuar (acciones)
#sin embargo, para poderlo hacer, siempre conviene en un entorno
#en este caso, vamos a trabajar con una matriz que representa un entorno simple

entorno = [  # 1 = polvo, 0 = limpio
    [0,0,0,1],
    [1,0,1,0],
    [1,1,0,0],
    [0,1,1,0]
]

posicion = (0,0)
orientacion = "S"

flechas = {
    "N": "^",
    "S": "v",
    "E": ">",
    "O": "<"
}

#pero para eso es necesario genera el grid ahora como un grafo

def construir_grafo(entorno):
    # vamos a construir nuestro entorno de grid hacia la representacion del diccionario como una lista de adyacencia
    #cada celda tiene entre 2 y 4 vecinos dependiendo de su posicion (norte, sur, este, oeste)
    #vamos a definir el ancho y alto del entorno, para ver quienes son los nodos de la esquina, bordes y centro
    ancho = len(entorno[0])
    alto = len(entorno)

    grafo = {}#esto es un diccionario vacio
    #vamos a recorrer el grid (todas las celdas) para ver sus vecinos
    
    for y in range(alto):
        for x in range(ancho):
            u = (x, y) #cada nodo es una tupla (x, y)
            vecinos = [] #lista de vecinos

            #verificar cada direccion y agregar los vecinos validos
            #norte ^ -> N=x, y-1
            if y > 0:
                vecinos.append((x, y-1))
            #este > -> E=x+1, y
            if x < ancho - 1:
                vecinos.append((x+1, y))
            #sur v -> S=x, y+1
            if y < alto - 1:
                vecinos.append((x, y+1))
            #oeste < -> O=x-1, y
            if x > 0:
                vecinos.append((x-1, y))

            candidatos = [
                (x, y-1), #N
                (x+1, y), #E
                (x, y+1), #S
                (x-1, y)  #O
            ]

            for newx, newy in candidatos:
                #validamos los limites del entorno
                #si 0 <= newx < ancho nos sirve
                #si 0 <= newy < alto nos sirve
                if 0 <= newx < ancho and 0 <= newy < alto:
                    vecinos.append((newx, newy)) #si esta dentro de los limites, es un vecino valido, lo añadimos

            grafo[u] = vecinos #asignar la lista de vecinos al nodo en el grafo
    return grafo

########### es para poder generar nuestro mapa o plan de limpieza ###########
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

########### fin ###########

def mostrar_entorno(entorno, posicion, orientacion):
    x, y = posicion
    for i in range(len(entorno)):
        fila = ""
        for j in range(len(entorno[0])):
            if (i, j) == (y, x):
                fila += flechas.get(orientacion, "R") + " "
            elif entorno[i][j] == 1:
                fila += "* "
            else:
                fila += ". "
        print(fila)
    print()

def agente_bfs(entorno, posicion, orientacion, movimiento,plan):
    x, y = posicion

    # 1) Si hay polvo, aspirar
    if entorno[y][x] == 1:
        return "Aspirar", plan,movimiento

    # 2) Si ya no hay polvo, y no hay donde ir, vamos a parar
    if plan >= len([plan+1]):
        return "Termine"

    # 3) Si la siguiente celda objetivo está adelante, segun el dfs existe, avanza
    objetivox, objetivoy = plan[plan]+1

    # 4) Decidimos hacia donde me tengo que mover

    decx = objetivox - x
    decy = objetivoy - y


    if decx == 1 and decy == 0:  # objetivo a la derecha

    #vamos a hacer la lista de orientaciones deseada para poder acomodar al agente con base a la celda objetivo
        orientacion = "E"
    elif decx == -1 and decy == 0:  # objetivo a la izquierda
        orientacion = "O"
    elif decx == 0 and decy == 1:  # objetivo abajo
        orientacion = "S"
    elif decx == 0 and decy == -1:  # objetivo arriba
        orientacion = "N"
    # 5) Ahora que ya sabemos la orientacion deseada, decidimos si girar o avanzar
    if orientacion == "N":
    
       

def agente_v4(entorno, posicion, orientacion, movimiento):
    x, y = posicion

    # Si hay polvo, aspirar
    if entorno[y][x] == 1:
        return "Aspirar", movimiento

    # Calcular celda al frente
    if orientacion == "N":
        newx, newy = x, y-1
    elif orientacion == "S":
        newx, newy = x, y+1
    elif orientacion == "E":
        newx, newy = x+1, y
    else:  # O
        newx, newy = x-1, y

    # Si puede avanzar, avanza
    if 0 <= newx < len(entorno[0]) and 0 <= newy < len(entorno):
        return "Mover hacia delante", movimiento

    # Si no puede avanzar:
    # primero gira a la izquierda
    if movimiento == 0:
        return "Gira izquierda", 1

    # si sigue bloqueado, gira a la derecha
    if movimiento == 1:
        return "Gira derecha", 2

    # si sigue bloqueado, retrocede
    return "Avanza hacia atras", 0

def ejecutar_v4(entorno, posicion, orientacion, accion):
    x, y = posicion
    newx, newy = x, y

    if accion == "Aspirar":
        entorno[y][x] = 0

    elif accion == "Gira izquierda":
        if orientacion == "N":
            orientacion = "O"
        elif orientacion == "O":
            orientacion = "S"
        elif orientacion == "S":
            orientacion = "E"
        else:
            orientacion = "N"

    elif accion == "Gira derecha":
        if orientacion == "N":
            orientacion = "E"
        elif orientacion == "E":
            orientacion = "S"
        elif orientacion == "S":
            orientacion = "O"
        else:
            orientacion = "N"

    elif accion == "Mover hacia delante":
        if orientacion == "N":
            newx, newy = x, y-1
        elif orientacion == "S":
            newx, newy = x, y+1
        elif orientacion == "E":
            newx, newy = x+1, y
        else:
            newx, newy = x-1, y

    elif accion == "Avanza hacia atras":
        if orientacion == "N":
            newx, newy = x, y+1
        elif orientacion == "S":
            newx, newy = x, y-1
        elif orientacion == "E":
            newx, newy = x-1, y
        else:
            newx, newy = x+1, y

    return entorno, (newx, newy), orientacion

# SIMULACIÓN
movimiento = 0 #esto lo hace ser un agente con modelo (memoria pero limitada)
grafo_grid=construir_grafo(entorno)
print(grafo_grid)

for paso in range(20):
    print(f"Paso {paso}:")
    mostrar_entorno(entorno, posicion, orientacion)
    accion, movimiento = agente_v4(entorno, posicion, orientacion, movimiento)
    print("Acción:", accion)
    entorno, posicion, orientacion = ejecutar_v4(entorno, posicion, orientacion, accion)
