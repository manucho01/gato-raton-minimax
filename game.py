import random

# -------------------------
# 1) Configuración del juego
# -------------------------
# Podés cambiar estos valores para probar distintos tamaños y duración.
FILAS = 6
COLUMNAS = 6
TURNOS_MAX = 25

# Profundidad: cuántos pasos hacia adelante “imagina” la IA.
# 2 es una buena opción para que sea rápido y fácil de entender.
PROFUNDIDAD = 2

# Movimientos en 4 direcciones (arriba, abajo, izquierda, derecha).
MOVS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


# -------------------------
# 2) Funciones básicas del tablero
# -------------------------
def dentro_del_tablero(pos):
    """Devuelve True si la posición está dentro del tablero."""
    f, c = pos
    return 0 <= f < FILAS and 0 <= c < COLUMNAS # Revisar sintaxis


def vecinos(pos):
    """
    Devuelve las posiciones posibles a las que puedo ir desde 'pos'
    sin salirme del tablero.
    """
    f, c = pos
    opciones = []
    for df, dc in MOVS:
        nueva = (f + df, c + dc)
        if dentro_del_tablero(nueva):
            opciones.append(nueva)
    return opciones


def manhattan(a, b):
    """
    Distancia Manhattan:
    cuenta cuántos pasos mínimos faltan si solo me muevo en 4 direcciones.
    """
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# -------------------------
# 3) Reglas de fin del juego
# -------------------------
def termino(raton, gato, turnos_restantes):
    """
    El juego termina si:
    - el gato atrapa al ratón (misma casilla)
    - se terminan los turnos (el ratón “escapa”)
    """
    if raton == gato:
        return True
    if turnos_restantes <= 0:
        return True
    return False


# -------------------------
# 4) Puntaje del estado (para la IA)
# -------------------------
def evaluar(raton, gato):
    """
    Este número es “qué tan buena es la situación para el ratón”.

    - Si el gato ya atrapó al ratón: es lo peor posible.
    - Si no: mientras más lejos esté el ratón del gato, mejor.
    """
    if raton == gato:
        return float("-inf")  # peor caso para el ratón

    # Si no lo atraparon, al ratón le conviene alejarse.
    return manhattan(raton, gato)


# -------------------------
# 5) Minimax (la parte “inteligente”)
# -------------------------
def minimax(turno, raton, gato, profundidad, turnos_restantes):
    """
    turno:
      - "raton" significa que el ratón elige (quiere el mejor resultado para él)
      - "gato"  significa que el gato elige (quiere el peor resultado para el ratón)

    devuelve:
      (mejor_valor, mejor_siguiente_posicion)
    """

    # Caso base: si ya no quiero seguir mirando al futuro, o el juego terminó,
    # entonces devuelvo un puntaje y listo.
    if profundidad == 0 or termino(raton, gato, turnos_restantes):
        return evaluar(raton, gato), None

    if turno == "raton":
        # El ratón busca el valor más alto (mejor para él).
        mejor_valor = float("-inf")
        mejores = []

        for prox_raton in vecinos(raton):
            valor, _ = minimax("gato", prox_raton, gato, profundidad - 1, turnos_restantes)

            if valor > mejor_valor:
                mejor_valor = valor
                mejores = [prox_raton]
            elif valor == mejor_valor:
                mejores.append(prox_raton)

        # Si hay empate entre varias opciones buenas, elijo una al azar.
        return mejor_valor, random.choice(mejores) if mejores else None

    else:
        # El gato busca el valor más bajo (peor para el ratón).
        mejor_valor = float("inf")
        mejores = []

        for prox_gato in vecinos(gato):
            valor, _ = minimax("raton", raton, prox_gato, profundidad - 1, turnos_restantes)

            if valor < mejor_valor:
                mejor_valor = valor
                mejores = [prox_gato]
            elif valor == mejor_valor:
                mejores.append(prox_gato)

        return mejor_valor, random.choice(mejores) if mejores else None


# -------------------------
# 6) Mostrar tablero
# -------------------------
def imprimir_tablero(gato, raton):
    """Dibuja el tablero con emojis para ver el estado actual."""
    tablero = [["⬜" for _ in range(COLUMNAS)] for _ in range(FILAS)]

    gf, gc = gato
    rf, rc = raton
    tablero[gf][gc] = "🐱"
    tablero[rf][rc] = "🐭"

    for fila in tablero:
        print("".join(fila))
    print()


# -------------------------
# 7) Juego principal
# -------------------------
def main():
    # Posiciones iniciales (podés cambiarlas si querés)
    gato = (0, 0)
    raton = (2, 2)

    turnos = TURNOS_MAX

    print("Inicio:")
    imprimir_tablero(gato, raton)

    # Requisito: el ratón hace 1 movimiento al azar al inicio.
    raton = random.choice(vecinos(raton))
    print("Ratón hizo 1 movimiento al azar:")
    imprimir_tablero(gato, raton)

    # Luego del movimiento al azar, ambos usan minimax.
    while not termino(raton, gato, turnos):

        # Turno del ratón (MAX)
        _, mov_r = minimax("raton", raton, gato, PROFUNDIDAD, turnos)
        if mov_r is not None:
            raton = mov_r

        # Si ya fue atrapado, termina
        if raton == gato:
            imprimir_tablero(gato, raton)
            print("Ganó el gato 🐱 (atrapó al ratón)")
            return

        # Turno del gato (MIN)
        _, mov_g = minimax("gato", raton, gato, PROFUNDIDAD, turnos)
        if mov_g is not None:
            gato = mov_g

        turnos -= 1
        imprimir_tablero(gato, raton)

    # Si terminó por turnos y no fue atrapado, el ratón “escapó”
    if turnos <= 0 and raton != gato:
        print("Ganó el ratón 🐭 (escapó por turnos)")


if __name__ == "__main__":
    main()