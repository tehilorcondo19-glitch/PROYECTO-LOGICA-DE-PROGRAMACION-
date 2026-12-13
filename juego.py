# ==========================================================
#  Juego: Piedra, Papel o Tijera
#  Autor: Condo Taco Tehilor Stalyn
#  Materia: Lógica de Programación - UIDE
#  Versión final: usa listas, tuplas, diccionarios y funciones
# ==========================================================

import random  # Permite que la computadora elija al azar

# ----- TUPLA: las opciones no cambian nunca (es inmutable) -----
OPCIONES = ("Piedra", "Papel", "Tijera")

# ----- DICCIONARIO: a quién le gana cada opción -----
# clave = jugada, valor = la jugada a la que le gana
LE_GANA_A = {
    1: 3,   # Piedra le gana a Tijera
    2: 1,   # Papel le gana a Piedra
    3: 2,   # Tijera le gana a Papel
}

# ----- DICCIONARIO: texto que se muestra para cada resultado -----
TEXTO_RESULTADO = {"usuario": "Ganaste", "computadora": "Perdiste", "empate": "Empate"}


# ----------------------------------------------------------
# FUNCIÓN: mostrar el menú principal (no recibe ni devuelve nada)
# ----------------------------------------------------------
def mostrar_menu():
    print("\n========== MENÚ ==========")
    print("1. Jugar una ronda")
    print("2. Jugar una serie de rondas")
    print("3. Ver reglas")
    print("4. Ver marcador")
    print("5. Ver historial de jugadas")
    print("6. Salir")
    print("==========================")


# ----------------------------------------------------------
# FUNCIÓN: mostrar las reglas recorriendo el diccionario
# ----------------------------------------------------------
def mostrar_reglas():
    print("\n--- REGLAS ---")
    for ganadora, perdedora in LE_GANA_A.items():
        print("•", OPCIONES[ganadora - 1], "le gana a", OPCIONES[perdedora - 1])
    print("• Si eligen lo mismo, es empate")


# ----------------------------------------------------------
# FUNCIÓN: pedir un número válido
# Recibe el mensaje y la lista de opciones permitidas
# Devuelve el número elegido (bucle while hasta que sea válido)
# ----------------------------------------------------------
def pedir_opcion(mensaje, validas):
    while True:
        eleccion = input(mensaje)
        if eleccion in validas:          # operador "in" con una lista
            return int(eleccion)
        print("Opción inválida. Intenta de nuevo.")


# ----------------------------------------------------------
# FUNCIÓN: decidir quién gana
# Recibe las dos jugadas y devuelve "empate", "usuario" o "computadora"
# ----------------------------------------------------------
def determinar_ganador(usuario, computadora):
    if usuario == computadora:
        return "empate"
    elif LE_GANA_A[usuario] == computadora:   # se consulta el diccionario
        return "usuario"
    else:
        return "computadora"


# ----------------------------------------------------------
# FUNCIÓN: jugar una ronda
# Recibe el marcador (diccionario) y el historial (lista).
# Como son estructuras, se pasan por referencia: los cambios se guardan.
# ----------------------------------------------------------
def jugar_ronda(marcador, historial):
    usuario = pedir_opcion("\n1 = Piedra   2 = Papel   3 = Tijera\nElige tu jugada: ", ["1", "2", "3"])
    computadora = random.randint(1, 3)

    print("Tú elegiste:", OPCIONES[usuario - 1])
    print("La computadora eligió:", OPCIONES[computadora - 1])

    resultado = determinar_ganador(usuario, computadora)

    if resultado == "empate":
        print(">> ¡Empate!")
        marcador["empates"] += 1
    elif resultado == "usuario":
        print(">> ¡Ganaste!")
        marcador["victorias"] += 1
    else:
        print(">> Perdiste")
        marcador["derrotas"] += 1

    # Se guarda la ronda en la lista como una tupla
    historial.append((OPCIONES[usuario - 1], OPCIONES[computadora - 1], resultado))
    return resultado


# ----------------------------------------------------------
# FUNCIÓN: jugar una serie de rondas
# "rondas=3" es un parámetro por omisión: si no se envía, vale 3.
# Devuelve DOS valores: los puntos del usuario y los de la computadora.
# ----------------------------------------------------------
def jugar_serie(marcador, historial, rondas=3):
    puntos_usuario = 0
    puntos_compu = 0

    for ronda in range(1, rondas + 1):
        print("\n----- RONDA", ronda, "de", rondas, "-----")
        resultado = jugar_ronda(marcador, historial)
        if resultado == "usuario":
            puntos_usuario += 1
        elif resultado == "computadora":
            puntos_compu += 1

    return puntos_usuario, puntos_compu


# ----------------------------------------------------------
# FUNCIÓN: mostrar el marcador recorriendo el diccionario
# ----------------------------------------------------------
def mostrar_marcador(nombre, marcador):
    print("\n--- MARCADOR DE", nombre.upper(), "---")
    for clave, valor in marcador.items():
        print(clave.capitalize() + ":", valor)


# ----------------------------------------------------------
# FUNCIÓN: mostrar el historial de jugadas (lista de tuplas)
# ----------------------------------------------------------
def mostrar_historial(historial):
    print("\n--- HISTORIAL ---")
    if len(historial) == 0:
        print("Todavía no has jugado.")
        return
    for numero, (tu, compu, resultado) in enumerate(historial, start=1):
        print(numero, "-", tu, "vs", compu, "->", TEXTO_RESULTADO[resultado])
    print("Total de rondas jugadas:", len(historial))


# ==========================================================
#  PROGRAMA PRINCIPAL
# ==========================================================
def main():
    print("=== BIENVENIDO A PIEDRA, PAPEL O TIJERA ===")
    nombre = input("¿Cómo te llamas? ").strip() or "Jugador"

    marcador = {"victorias": 0, "derrotas": 0, "empates": 0}   # diccionario
    historial = []                                             # lista vacía

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = pedir_opcion("Elige una opción del menú: ", ["1", "2", "3", "4", "5", "6"])

        if opcion == 1:
            jugar_ronda(marcador, historial)
        elif opcion == 2:
            rondas = pedir_opcion("¿Cuántas rondas quieres jugar? (3 o 5): ", ["3", "5"])
            tus_puntos, puntos_compu = jugar_serie(marcador, historial, rondas)
            print("\n*** RESULTADO DE LA SERIE ***")
            print(nombre + ":", tus_puntos, " | Computadora:", puntos_compu)
            if tus_puntos > puntos_compu:
                print("¡Ganaste la serie!")
            elif puntos_compu > tus_puntos:
                print("La computadora ganó la serie.")
            else:
                print("La serie terminó en empate.")
        elif opcion == 3:
            mostrar_reglas()
        elif opcion == 4:
            mostrar_marcador(nombre, marcador)
        elif opcion == 5:
            mostrar_historial(historial)

    print("\nResumen final:")
    mostrar_marcador(nombre, marcador)
    print("¡Gracias por jugar,", nombre + "!")


main()
