# TEXAS HOLD'EM SIMPLE (version 3) - Jugador contra el computador
# Cada jugador tiene 2 cartas propias y hay 5 cartas en la mesa.
# Se juega con la mejor mano de 5 cartas entre las 7 disponibles.
import random

palos = ["♠", "♥", "♦", "♣"]
valores = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
nombres_manos = ["Carta alta", "Par", "Doble par", "Trío", "Escalera",
                 "Color", "Full house", "Póker", "Escalera de color"]


def crear_mazo():
    # Crea las 52 cartas y las revuelve
    mazo = []
    for palo in palos:
        for valor in valores:
            mazo.append(valor + palo)
    random.shuffle(mazo)
    return mazo


def valor_carta(carta):
    # Devuelve un numero para la carta (2 hasta 14, el A vale 14)
    valor = carta[:-1]  # quita el palo (la ultima letra)
    return valores.index(valor) + 2


def mostrar(cartas):
    # Muestra una lista de cartas en una linea
    texto = ""
    for carta in cartas:
        texto = texto + carta + "   "
    print(texto)


def pedir_numero(mensaje, maximo):
    # Pide un numero entre 1 y maximo, y repite la pregunta hasta que sea valido
    while True:
        texto = input(mensaje + " (1 a " + str(maximo) + "): ")
        if not texto.isdigit():
            print("Escribe solo numeros.")
        else:
            numero = int(texto)
            if numero >= 1 and numero <= maximo:
                return numero
            print("El numero debe estar entre 1 y", maximo)


def evaluar(mano):
    # Recibe 5 cartas. Devuelve el nivel de la mano (0 a 8)
    # y una lista de numeros para desempatar
    numeros = []
    for carta in mano:
        numeros.append(valor_carta(carta))
    numeros.sort()

    # cuantas veces se repite cada numero (ej: [3, 3, 3, 2, 2] es un full)
    repetidos = []
    for n in numeros:
        repetidos.append(numeros.count(n))
    repetidos.sort(reverse=True)

    # es color si todas las cartas tienen el mismo palo
    color = True
    for carta in mano:
        if carta[-1] != mano[0][-1]:
            color = False

    # es escalera si los numeros van seguidos
    escalera = True
    for i in range(4):
        if numeros[i + 1] != numeros[i] + 1:
            escalera = False

    # caso especial: escalera A-2-3-4-5 (el A cuenta como 1)
    rueda = (numeros == [2, 3, 4, 5, 14])
    if rueda:
        escalera = True

    # lista para desempatar: primero los numeros que mas se repiten,
    # y entre los que se repiten igual, el mas alto primero
    desempate = []
    for veces in [4, 3, 2, 1]:
        for n in range(14, 1, -1):
            if numeros.count(n) == veces:
                desempate.append(n)
    if rueda:
        desempate = [5]

    # decidir el nivel de la mano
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


def comparar(nivel1, des1, nivel2, des2):
    # Devuelve 1 si gana la mano 1, 2 si gana la mano 2, 0 si empatan
    # (Python puede comparar listas con > y <, compara elemento por elemento)
    if nivel1 > nivel2:
        return 1
    if nivel1 < nivel2:
        return 2
    if des1 > des2:
        return 1
    if des1 < des2:
        return 2
    return 0


def mejor_mano(cartas):
    # Recibe 7 cartas y busca la mejor mano de 5.
    # Prueba todas las formas de quitar 2 cartas.
    mejor_nivel = -1
    mejor_des = []
    for i in range(len(cartas)):
        for j in range(i + 1, len(cartas)):
            mano = []
            for k in range(len(cartas)):
                if k != i and k != j:
                    mano.append(cartas[k])
            nivel, des = evaluar(mano)
            if comparar(nivel, des, mejor_nivel, mejor_des) == 1:
                mejor_nivel = nivel
                mejor_des = des
    return mejor_nivel, mejor_des


def pc_acepta(mano_pc, mesa):
    # El computador decide si iguala una subida.
    # Iguala si tiene alguna pareja, una carta alta (Q, K o A), o a veces por farol.
    cartas = mano_pc + mesa
    numeros = []
    for carta in cartas:
        numeros.append(valor_carta(carta))
    repetida = 0
    for n in numeros:
        if numeros.count(n) > repetida:
            repetida = numeros.count(n)
    if repetida >= 2:
        return True
    if valor_carta(mano_pc[0]) >= 12 or valor_carta(mano_pc[1]) >= 12:
        return True
    return random.randint(1, 100) <= 30  # 30% de las veces hace un farol


def jugar():
    fichas = 100
    seguir = "s"

    print("=== TEXAS HOLD'EM SIMPLE ===")
    print("Empiezas con", fichas, "fichas.")
    print("El computador iguala tu apuesta inicial. Despues del flop, el turn")
    print("y el river puedes seguir, subir o retirarte.")

    while seguir == "s" and fichas > 0:
        print()
        print("Fichas:", fichas)
        apuesta = pedir_numero("Cuanto apuestas para entrar a la mano?", fichas)
        fichas = fichas - apuesta
        pozo = apuesta * 2  # tu apuesta + la del computador

        mazo = crear_mazo()
        mano_jugador = [mazo.pop(), mazo.pop()]
        mano_pc = [mazo.pop(), mazo.pop()]
        mesa = []
        ganador = ""  # se llena cuando alguien gana o se retira

        print()
        print("Tus cartas:")
        mostrar(mano_jugador)

        etapas = ["FLOP", "TURN", "RIVER"]
        cantidades = [3, 1, 1]  # cuantas cartas se abren en cada etapa
        for e in range(3):
            if ganador == "":
                for i in range(cantidades[e]):
                    mesa.append(mazo.pop())
                print()
                print("---", etapas[e], "--- Pozo:", pozo)
                print("Mesa:")
                mostrar(mesa)
                print("Tus cartas:")
                mostrar(mano_jugador)

                accion = input("[Enter] seguir   [s] subir   [r] retirarse: ").lower()
                if accion == "r":
                    ganador = "pc"
                    print("Te retiraste.")
                elif accion == "s":
                    if fichas == 0:
                        print("No tienes fichas para subir, sigues.")
                    else:
                        monto = pedir_numero("Cuanto subes?", fichas)
                        fichas = fichas - monto
                        if pc_acepta(mano_pc, mesa):
                            print("El computador iguala.")
                            pozo = pozo + monto * 2
                        else:
                            print("El computador se retira.")
                            pozo = pozo + monto
                            ganador = "jugador"

        # si nadie se retiro, se comparan las manos (showdown)
        if ganador == "":
            nivel_j, des_j = mejor_mano(mano_jugador + mesa)
            nivel_pc, des_pc = mejor_mano(mano_pc + mesa)
            print()
            print("=== RESULTADO ===")
            print("Mesa:")
            mostrar(mesa)
            print("Tus cartas:")
            mostrar(mano_jugador)
            print("Cartas del computador:")
            mostrar(mano_pc)
            print("Tienes:", nombres_manos[nivel_j])
            print("El computador tiene:", nombres_manos[nivel_pc])

            resultado = comparar(nivel_j, des_j, nivel_pc, des_pc)
            if resultado == 1:
                ganador = "jugador"
            elif resultado == 2:
                ganador = "pc"
            else:
                ganador = "empate"

        # pagar el pozo
        print()
        if ganador == "jugador":
            print("¡Ganaste el pozo de", pozo, "fichas!")
            fichas = fichas + pozo
        elif ganador == "pc":
            print("El computador gana el pozo.")
        else:
            print("Empate, se reparte el pozo.")
            fichas = fichas + pozo // 2

        if fichas > 0:
            seguir = input("Otra mano? (s/n): ").lower()

    print()
    if fichas <= 0:
        print("Te quedaste sin fichas. Fin del juego.")
    else:
        print("Te vas con", fichas, "fichas. ¡Gracias por jugar!")


jugar()
