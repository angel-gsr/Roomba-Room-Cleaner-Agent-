#version basica de agente inteligente

#un agente inteligente es una entidad que percibe su entorno a través de sensores y actúa sobre ese entorno mediante actuadores para lograr ciertos objetivos o metas.

#un agente inteligente necesita sensar (percibir) y actuar (acciones)
#sin embargo, para poderlo hacer, siempre conviene en un entorno
#en este caso, vamos a trabajar con una matriz que representa un entorno simple

entorno = [ #1 significa que hay polvo, 0 significa que no hay polvo
    [0,0,0,1],
    [1,0,1,0],
    [1,1,0,0],
    [0,1,1,0]
]



posicion = (0,0) #posicion inicial del agente
orientacion = "S"

flechas={
    "N": "^",
    "S": "v",
    "E": ">",
    "O": "<"
}

def mostrar_entorno(entorno,posicion): #esto simula el entorno visual del agente
    x,y = posicion
    for i in range(len(entorno)): #recorrer fila
        fila= ""
        for j in range(len(entorno[0])):
            if (i,j)== (y,x):
                fila += flechas.get(orientacion,"R")+ "" #R representa al agente
            elif entorno[i][j] == 1:
                fila += "* " #* representa polvo
            else:
                fila += ". " #. representa espacio limpio
        print(fila)
    print("\n")

#def girar_izquierda(orientacion):

#def girar_derecha(orientacion):

#posicion = (0,0) #posicion inicial del agente
#mostrar_entorno(entorno,posicion)  

def agente_v3(entorno, posicion, orientacion, movimiento): #percepcion y accion
    x,y = posicion
    if entorno[y][x] == 1: #si hay polvo en la posicion actual
        return "Aspirar",movimiento
    # al tener mas info, cambia la forma en que vamos a mover al agente
    # esto lo hara inteligente, pero todavia no es racional
    # necesitamos calcular el frente segun la orientacion
    if orientacion == "N":
        newx,newy = x, y-1
    elif orientacion == "S":
        newx,newy = x, y+1
    elif orientacion == "E":
        newx,newy = x+1, y
    elif orientacion == "O":
        newx,newy = x-1, y
    
    if 0 <= newx < len(entorno[0]) and 0 <= newy < len(entorno):
        return "Mover hacia delante",movimiento
  
    if movimiento > 2:
        return "Avanza hacia atras", 0
    
    return "Avanza izquierda",movimiento + 1

    # if pa girar a la izquierda, y despues a la derecha

def ejecutar_v3(entorno, posicion, orientacion, accion): #ejecucion
    x,y = posicion
    newx, newy = x, y

    if accion == "Aspirar":
        entorno[y][x] = 0 #eliminar polvo

    elif accion == "Gira izquierda":
        if orientacion == "N":
            orientacion = "O"
        elif orientacion == "O":
            orientacion = "S"
        elif orientacion == "S":
            orientacion = "E"  
        else: #orientacion E
            orientacion = "N"   
    elif accion == "Gira derecha":
        if orientacion == "N":
            orientacion = "E"
        elif orientacion == "E":
            orientacion = "S"
        elif orientacion == "S":
            orientacion = "O"  
        else: #orientacion O
            orientacion = "N"

    elif accion == "Mover hacia delante":
        if orientacion == "N":
            newx,newy = x, y-1
        elif orientacion == "S":
            newx,newy = x, y+1
        elif orientacion == "E":
            newx,newy = x+1, y  
        else: #orientacion O
            newx,newy = x-1, y

    elif accion == "Avanza hacia atras":
        if orientacion == "N":
            newx,newy = x, y+1
        elif orientacion == "E":
            newx,newy = x-1, y 
        elif orientacion == "S":
            newx,newy = x, y-1 
        else: #orientacion O
            newx,newy = x-1, y
    return entorno, (newx,newy), orientacion
movimiento=0
for paso in range(20):
    print(f"Paso {paso}:")

    mostrar_entorno(entorno,posicion)
    accion,movimiento= agente_v3(entorno,posicion,orientacion,movimiento)
    print ("Accion: ", accion)
    entorno, posicion, orientacion = ejecutar_v3(entorno, posicion, orientacion, accion)

    #en vez de ir a derecha p izquierda, y ver como puede ir hacia atras o hacia delante