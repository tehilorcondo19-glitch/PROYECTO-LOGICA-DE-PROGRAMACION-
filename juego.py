# Juego: Piedra, Papel o Tijera
# Materia: Lógica de Programación - UIDE

import random  # Sirve para que la computadora elija al azar

opciones = ["Piedra", "Papel", "Tijera"]
jugar = "s"

print("=== PIEDRA, PAPEL O TIJERA ===")

while jugar == "s":
    # 1. El usuario elige
    print("\n1 = Piedra   2 = Papel   3 = Tijera")
    eleccion = input("Elige una opción: ")

    # 2. ¿Eligió 1, 2 o 3?
    if eleccion != "1" and eleccion != "2" and eleccion != "3":
        print("Opción inválida. Intenta de nuevo.")
        continue  # Vuelve a pedir la opción

    usuario = int(eleccion)

    # 3. La computadora elige al azar
    computadora = random.randint(1, 3)

    # 4. Mostrar la jugada de ambos
    print("Tú elegiste:", opciones[usuario - 1])
    print("La computadora eligió:", opciones[computadora - 1])

    # 5. ¿Eligieron lo mismo?
    if usuario == computadora:
        print("¡Empate!")
    # 6. ¿El usuario le gana a la computadora?
    elif (usuario == 1 and computadora == 3) or \
         (usuario == 2 and computadora == 1) or \
         (usuario == 3 and computadora == 2):
        print("¡Ganaste!")
    else:
        print("Perdiste")

    # 7. ¿Quiere jugar otra vez?
    jugar = input("\n¿Quieres jugar otra vez? (s/n): ").lower()

print("¡Gracias por jugar!") 