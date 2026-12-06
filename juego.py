# ==========================================================
#  Juego: Piedra, Papel o Tijera
#  Materia: Lógica de Programación - UIDE
#  Paso 2: Desarrollo del programa
# ==========================================================

import random  # Permite que la computadora elija al azar

# ----- Datos del juego -----
OPCIONES = ["Piedra", "Papel", "Tijera"]

# Marcador general (se guarda mientras el programa está abierto)
victorias = 0
derrotas = 0
empates = 0


# ----------------------------------------------------------
# FUNCIÓN: mostrar el menú principal
# ----------------------------------------------------------
def mostrar_menu():
    print("\n========== MENÚ ==========")
    print("1. Jugar una ronda")
    print("2. Jugar 3 rondas seguidas")
    print("3. Ver reglas")
    print("4. Ver marcador")
    print("5. Salir")
    print("==========================")


# ----------------------------------------------------------
# FUNCIÓN: mostrar las reglas
# Usa un bucle FOR para recorrer la lista de reglas
# ----------------------------------------------------------
def mostrar_reglas():
    reglas = [
        "Piedra rompe Tijera",
        "Papel envuelve Piedra",
        "Tijera corta Papel",
        "Si eligen lo mismo, es empate",
    ]
    print("\n--- REGLAS ---")
    for regla in reglas:
        print("•", regla)


# ----------------------------------------------------------
# FUNCIÓN: pedir la jugada al usuario
# Usa un bucle WHILE que se repite hasta que la opción sea válida
# ----------------------------------------------------------
def pedir_jugada():
    while True:
        print("\n1 = Piedra   2 = Papel   3 = Tijera")
        eleccion = input("Elige tu jugada: ")

        # Condicional: solo se aceptan 1, 2 o 3
        if eleccion in ["1", "2", "3"]:
            return int(eleccion)
        else:
            print("Opción inválida. Intenta de nuevo.")


# ----------------------------------------------------------
# FUNCIÓN: decidir quién gana
# Devuelve: "empate", "usuario" o "computadora"
# ----------------------------------------------------------
def determinar_ganador(usuario, computadora):
    if usuario == computadora:
        return "empate"
    # Las 3 formas en que gana el usuario
    elif (usuario == 1 and computadora == 3) or \
         (usuario == 2 and computadora == 1) or \
         (usuario == 3 and computadora == 2):
        return "usuario"
    else:
        return "computadora"


# ----------------------------------------------------------
# FUNCIÓN: jugar una ronda completa
# Actualiza el marcador y devuelve el resultado
# ----------------------------------------------------------
def jugar_ronda():
    global victorias, derrotas, empates

    usuario = pedir_jugada()
    computadora = random.randint(1, 3)  # La computadora elige al azar

    print("Tú elegiste:", OPCIONES[usuario - 1])
    print("La computadora eligió:", OPCIONES[computadora - 1])

    resultado = determinar_ganador(usuario, computadora)

    # Condicional: mostrar el resultado y sumar al marcador
    if resultado == "empate":
        print(">> ¡Empate!")
        empates += 1
    elif resultado == "usuario":
        print(">> ¡Ganaste!")
        victorias += 1
    else:
        print(">> Perdiste")
        derrotas += 1

    return resultado


# ----------------------------------------------------------
# FUNCIÓN: jugar 3 rondas seguidas
# Usa un bucle FOR que se repite 3 veces
# ----------------------------------------------------------
def jugar_tres_rondas():
    puntos_usuario = 0
    puntos_compu = 0

    for ronda in range(1, 4):
        print("\n----- RONDA", ronda, "de 3 -----")
        resultado = jugar_ronda()

        if resultado == "usuario":
            puntos_usuario += 1
        elif resultado == "computadora":
            puntos_compu += 1

    # Resultado final de las 3 rondas
    print("\n*** RESULTADO FINAL ***")
    print("Tú:", puntos_usuario, " | Computadora:", puntos_compu)
    if puntos_usuario > puntos_compu:
        print("¡Ganaste la serie!")
    elif puntos_compu > puntos_usuario:
        print("La computadora ganó la serie.")
    else:
        print("La serie terminó en empate.")


# ----------------------------------------------------------
# FUNCIÓN: mostrar el marcador general
# ----------------------------------------------------------
def mostrar_marcador():
    print("\n--- MARCADOR ---")
    print("Victorias:", victorias)
    print("Derrotas: ", derrotas)
    print("Empates:  ", empates)


# ==========================================================
#  PROGRAMA PRINCIPAL
#  Bucle WHILE que mantiene el menú activo hasta elegir "Salir"
# ==========================================================
print("=== BIENVENIDO A PIEDRA, PAPEL O TIJERA ===")

opcion = ""
while opcion != "5":
    mostrar_menu()
    opcion = input("Elige una opción del menú: ")

    if opcion == "1":
        jugar_ronda()
    elif opcion == "2":
        jugar_tres_rondas()
    elif opcion == "3":
        mostrar_reglas()
    elif opcion == "4":
        mostrar_marcador()
    elif opcion == "5":
        print("\nResumen final:")
        mostrar_marcador()
        print("¡Gracias por jugar!")
    else:
        print("Opción del menú inválida.")