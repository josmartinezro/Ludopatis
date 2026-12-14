import random

palos = ["♠", "♥", "♦", "♣"]
valores = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
nombres_manos = ["Carta alta", "Par", "Doble par", "Trío", "Escalera",
                 "Color", "Full house", "Póker", "Escalera de color"]


def crear_mazo():
    mazo = []
    for palo in palos:
        for valor in valores:
            mazo.append(valor + palo)
    random.shuffle(mazo)
    return mazo


def valor_carta(carta):
    valor = carta[:-1] 
    return valores.index(valor) + 2


def mostrar(mano):
    texto = ""
    for i in range(len(mano)):
        texto = texto + "[" + str(i + 1) + "] " + mano[i] + "   "
    print(texto)


def evaluar(mano):
    numeros = []
    for carta in mano:
        numeros.append(valor_carta(carta))
    numeros.sort()

    repetidos = []
    for n in numeros:
        repetidos.append(numeros.count(n))
    repetidos.sort(reverse=True)

    color = True
    for carta in mano:
        if carta[-1] != mano[0][-1]:
            color = False

    escalera = True
    for i in range(4):
        if numeros[i + 1] != numeros[i] + 1:
            escalera = False

    desempate = 0
    maximo_rep = 0
    for n in numeros:
        veces = numeros.count(n)
        if veces > maximo_rep or (veces == maximo_rep and n > desempate):
            desempate = n
            maximo_rep = veces

    if escalera and color:
        nivel = 8
    elif repetidos[0] == 4:
        nivel = 7
    elif repetidos == [3, 3, 3, 2, 2]:
        nivel = 6
    elif color:
        nivel = 5
    elif escalera:
        nivel = 4
    elif repetidos[0] == 3:
        nivel = 3
    elif repetidos == [2, 2, 2, 2, 1]:
        nivel = 2
    elif repetidos[0] == 2:
        nivel = 1
    else:
        nivel = 0
    return nivel, desempate


def cambiar_cartas_pc(mano, mazo):
    nivel, desempate = evaluar(mano)
    cambiadas = 0
    if nivel < 4: 
        numeros = []
        for carta in mano:
            numeros.append(valor_carta(carta))
        for i in range(5):
            if numeros.count(numeros[i]) == 1:
                mano[i] = mazo.pop()
                cambiadas = cambiadas + 1
    return cambiadas


def pedir_apuesta(fichas):
    while True:
        texto = input("Cuanto quieres apostar? (1 a " + str(fichas) + "): ")
        if not texto.isdigit():
            print("Escribe solo numeros.")
        else:
            apuesta = int(texto)
            if apuesta >= 1 and apuesta <= fichas:
                return apuesta
            print("La apuesta debe estar entre 1 y", fichas)


def jugar():
    fichas = 100
    seguir = "s"

    print("=== POKER SIMPLE ===")
    print("Empiezas con", fichas, "fichas. Tu escoges cuanto apostar en cada mano.")

    while seguir == "s" and fichas > 0:
        print()
        print("Fichas:", fichas)
        apuesta = pedir_apuesta(fichas)
        mazo = crear_mazo()
        mano_jugador = []
        mano_pc = []
        for i in range(5):
            mano_jugador.append(mazo.pop())
            mano_pc.append(mazo.pop())

        print("Tu mano:")
        mostrar(mano_jugador)
        respuesta = input("Que cartas quieres cambiar? (ej: 1 3 5, o Enter para ninguna): ")
        posiciones = respuesta.split()
        for p in posiciones:
            if p.isdigit() and 1 <= int(p) <= 5:
                mano_jugador[int(p) - 1] = mazo.pop()

        cambiadas = cambiar_cartas_pc(mano_pc, mazo)
        print("El computador cambio", cambiadas, "cartas")

        print()
        print("Tu mano final:")
        mostrar(mano_jugador)
        print("Mano del computador:")
        mostrar(mano_pc)

        nivel_j, desempate_j = evaluar(mano_jugador)
        nivel_pc, desempate_pc = evaluar(mano_pc)
        print("Tienes:", nombres_manos[nivel_j])
        print("El computador tiene:", nombres_manos[nivel_pc])

        if nivel_j > nivel_pc:
            ganador = "jugador"
        elif nivel_j < nivel_pc:
            ganador = "pc"
        elif desempate_j > desempate_pc:
            ganador = "jugador"
        elif desempate_j < desempate_pc:
            ganador = "pc"
        else:
            ganador = "empate"

        if ganador == "jugador":
            print("¡Ganaste!")
            fichas = fichas + apuesta
        elif ganador == "pc":
            print("Perdiste.")
            fichas = fichas - apuesta
        else:
            print("Empate, nadie pierde fichas.")

        if fichas > 0:
            seguir = input("Otra mano? (s/n): ").lower()

    print()
    if fichas <= 0:
        print("Te quedaste sin fichas. Fin del juego.")
    else:
        print("Te vas con", fichas, "fichas. ¡Gracias por jugar!")


jugar()
