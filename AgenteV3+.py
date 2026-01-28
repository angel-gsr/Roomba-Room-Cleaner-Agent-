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

def mostrar_entorno(entorno, posicion):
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

def agente_v3(entorno, posicion, orientacion, movimiento):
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

def ejecutar_v3(entorno, posicion, orientacion, accion):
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
movimiento = 0
for paso in range(20):
    print(f"Paso {paso}:")
    mostrar_entorno(entorno, posicion)
    accion, movimiento = agente_v3(entorno, posicion, orientacion, movimiento)
    print("Acción:", accion)
    entorno, posicion, orientacion = ejecutar_v3(entorno, posicion, orientacion, accion)
