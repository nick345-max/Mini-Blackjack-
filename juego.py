import random

def crear_baraja():
    baraja = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']*4
    random.shuffle(baraja)
    return baraja

def valor_carta(carta):
    if carta in ['J','Q','K']:
        return 10
    elif carta == 'A':
        return 11
    else:
        return int(carta)

def mostrar_mano(jugador, mano, ocultar=False):
    if ocultar:
        print(f"{jugador} tiene: [{mano[0]}, '?']")
    else:
        total = sum([valor_carta(c) for c in mano])
        print(f"{jugador} tiene: {mano} (total={total})")

def jugar():
    baraja = crear_baraja()
    mano_jugador = [baraja.pop(), baraja.pop()]
    mano_casa = [baraja.pop(), baraja.pop()]

    while True:
        mostrar_mano("Jugador", mano_jugador)
        mostrar_mano("Casa", mano_casa, ocultar=True)
        opcion = input("¿Deseas (H)it o (S)tand? ").lower()
        if opcion == 'h':
            mano_jugador.append(baraja.pop())
            if sum([valor_carta(c) for c in mano_jugador]) > 21:
                print("¡Te pasaste! Pierdes.")
                return
        else:
            break

    while sum([valor_carta(c) for c in mano_casa]) < 17:
        mano_casa.append(baraja.pop())

    mostrar_mano("Casa", mano_casa)
    total_jugador = sum([valor_carta(c) for c in mano_jugador])
    total_casa = sum([valor_carta(c) for c in mano_casa])

    if total_jugador > total_casa or total_casa > 21:
        print("¡Ganaste!")
    elif total_jugador == total_casa:
        print("Empate.")
    else:
        print("¡Pierdes!")

if __name__ == "__main__":
    jugar()