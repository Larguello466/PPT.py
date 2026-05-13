jugador1 = input("¿Jugador 1, cuál es su nombre? ")
jugador2 = input("¿Jugador 2, cuál es su nombre? ")
nombrejugador1 = input(f"{jugador1} que elige: piedra, papel o tijera? ").strip().lower()
nombrejugador2 = input(f"{jugador2} que elige: piedra, papel o tijera? ").strip().lower()
if nombrejugador1 == nombrejugador2:
    print("ha sido un empate")
elif (nombrejugador1 == "piedra" and nombrejugador2 == "tijera") or (nombrejugador1 == "papel" and nombrejugador2 == "piedra") or (nombrejugador1 == "tijera" and nombrejugador2 == "papel"):
    print(f"{jugador1} ha ganado la partida")
else:
    print(f"{jugador2} ha ganado la partida")