# Estado global
posicion_x = 0


def adelante(pasos):
    global posicion_x
    posicion_x += pasos
    print(f"Tortuga avanza a la posición {posicion_x}")


def abajo():
    print("Tortuga baja una línea")


def reiniciar():
    global posicion_x
    posicion_x = 0
    print("Tortuga reiniciada a la posición 0")
