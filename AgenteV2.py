#version basica de agente inteligente

#un agente inteligente es una entidad que percibe su entorno a través de sensores y actúa sobre ese entorno mediante actuadores para lograr ciertos objetivos o metas.

#un agente inteligente necesita sensar (percibir) y actuar (acciones)
#sin embargo, para poderlo hacer, siempre conviene en un entorno
#en este caso, vamos a trabajar con una matriz que representa un entorno simple

entorno = [ #1 significa que hay polvo, 0 significa que no hay polvo
    [0,0,0,1],
    [0,0,1,0],
    [0,1,0,0],
    [0,1,1,0]
]

posicion = (0,0) #posicion inicial del agente
orientacion = "S"

def mostrar_entorno(entorno,posicion): #esto simula el entorno visual del agente
    x,y = posicion
    for i in range(len(entorno)): #recorrer fila
        fila= ""
        for j in range(len(entorno[0])):
            if (i,j)== (y,x):
                fila += "R " #R representa al agente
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

def agente_v2(entorno, posicion, movimiento): #percepcion y accion
    x,y = posicion
    if entorno[y][x] == 1: #si hay polvo en la posicion actual
        return "Aspirar",movimiento
    if y+1 >= len(entorno):
        return "Mover hacia delante",0 #moverse hacia adelante
    if movimiento > 2 and y-1 >= 0:
        return "Avanza hacia atras",0
    if y-1 > 0:
        return "Mover hacia atras" #moverse hacia atras
  #  if x+1 >= len(entorno):
    #    return "Girar izquierda",movimiento + 1
  #  if y+1 >= len(entorno):
    #    return "Girar derecha",movimiento + 1
        
    if x+1 <= len(entorno):
        return "Avanza izquierda",movimiento+1 
    if x-1 >= 0:
        return "Avanza derecha",movimiento+1 
    if y-1 >= 0:
        return "Avanza hacia atrás",0
    return "me atore vro"

def ejecutar_v2(entorno,posicion,accion): #ejecucion
    x,y = posicion
    if accion == "Aspirar":
        entorno[y][x] = 0 #eliminar polvo
    elif accion == "Avanza derecha":
        if x-1 >= 0:
            x = x - 1
    elif accion == "Avanza izquierda":
        if x+1 < len(entorno):
            x = x + 1
    elif accion == "Mover hacia delante":
        #evitar que choque
        if y+1 < len(entorno):
            y = y + 1
    elif accion == "Avanza hacia atras":
        if y-1 > 0:
            y = y - 1
    else:
            print("Chocar")
    return entorno, (x,y)

movimiento=0
for paso in range(20):
    print(f"Paso {paso}:")

    mostrar_entorno(entorno,posicion)
    accion,movimiento= agente_v2(entorno,posicion,movimiento)
    print ("Accion: ", accion)
    entorno, posicion= ejecutar_v2(entorno,posicion,accion)

    #en vez de ir a derecha p izquierda, y ver como puede ir hacia atras o hacia delante