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
posicion = (0,0) #posicion inicial del agente
mostrar_entorno(entorno,posicion)  

def agente_v1(entorno, posicion): #percepcion y accion
    x,y = posicion
    if entorno[y][x] == 1: #si hay polvo en la posicion actual
        return "Aspirar"
    else:
        return "Mover hacia delante" #moverse hacia adelante
    
def ejecutar_v1(entorno,posicion,accion): #ejecucion
    x,y = posicion
    if accion == "Aspirar":
        entorno[y][x] = 0 #eliminar polvo
    elif accion == "Mover hacia delante":
        #evitar que choque
        if y+1 < len(entorno[0]):
            y = y + 1
        else:
            print("Chocar")
    return entorno, (x,y)

posicion = (0,0) #posicion inicial del agente

for paso in range(3):
    print(f"Paso {paso}:")

    mostrar_entorno(entorno,posicion)
    accion= agente_v1(entorno,posicion) 
    print ("Accion: ", accion)
    entorno, posicion= ejecutar_v1(entorno,posicion,accion)