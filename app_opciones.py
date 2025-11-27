import random
import string
import os

def _limpiar_pantalla():
    """Función para limpiar la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def generador_contrasenas():
    """Genera una contraseña fuerte basada en la longitud especificada por el usuario."""
    _limpiar_pantalla()
    print("--- 🔐 GENERADOR DE CONTRASEÑAS ---")
    
    try:
        longitud = int(input("Ingrese la longitud deseada para la contraseña (mínimo 8): "))
        if longitud < 8:
            longitud = 8
            print("Longitud ajustada a 8 por seguridad.")
    except ValueError:
        print("Entrada inválida. Usando la longitud por defecto de 12.")
        longitud = 12

    # Conjunto de caracteres a usar: mayúsculas, minúsculas, dígitos y símbolos
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    # Aseguramos que la contraseña contenga al menos un carácter de cada tipo para mayor seguridad
    contrasena = []
    contrasena.append(random.choice(string.ascii_lowercase))
    contrasena.append(random.choice(string.ascii_uppercase))
    contrasena.append(random.choice(string.digits))
    contrasena.append(random.choice(string.punctuation))
    
    # Rellenamos el resto de la contraseña
    for _ in range(longitud - len(contrasena)):
        contrasena.append(random.choice(caracteres))
        
    # Mezclamos la lista y la convertimos a string
    random.shuffle(contrasena)
    contrasena_generada = "".join(contrasena)

    print("\n" + "="*40)
    print(f"Contraseña Generada: {contrasena_generada}")
    print("="*40)
    input("\nPresione ENTER para volver al menú de Opciones...")

# --- Lógica del Ta-Te-Ti (Usuario vs Usuario) ---

def _mostrar_tablero(tablero):
    """Muestra el tablero de Ta-Te-Ti en la consola."""
    _limpiar_pantalla()
    print("--- ❌⭕ Ta-Te-Ti (Usuario vs Usuario) ⭕❌ ---")
    print(f"\n {tablero[1]} | {tablero[2]} | {tablero[3]} ")
    print("---|---|---")
    print(f" {tablero[4]} | {tablero[5]} | {tablero[6]} ")
    print("---|---|---")
    print(f" {tablero[7]} | {tablero[8]} | {tablero[9]} ")
    print("\nPosiciones para jugar: 1-9")

def _verificar_ganador(tablero, jugador):
    """Verifica todas las posibles combinaciones ganadoras para el jugador."""
    ganar = [
        (1, 2, 3), (4, 5, 6), (7, 8, 9),  # Filas
        (1, 4, 7), (2, 5, 8), (3, 6, 9),  # Columnas
        (1, 5, 9), (3, 5, 7)              # Diagonales
    ]
    for a, b, c in ganar:
        if tablero[a] == tablero[b] == tablero[c] == jugador:
            return True
    return False

def ta_te_ti_uvs_u():
    """Implementación del juego Ta-Te-Ti (Gato/Tic-Tac-Toe) Usuario vs Usuario."""
    # Inicializa el tablero con números para indicar las posiciones
    tablero = {i: str(i) for i in range(1, 10)}
    turno = 'X'
    juego_terminado = False
    movimientos = 0

    while not juego_terminado:
        _mostrar_tablero(tablero)
        
        if movimientos == 9:
            print("¡Empate! No quedan movimientos.")
            juego_terminado = True
            break
        
        print(f"Turno de {turno} (Jugador {turno})")
        
        try:
            movimiento = int(input("Seleccione una posición (1-9): "))
            
            if movimiento not in range(1, 10):
                print("Error: Número de posición fuera de rango.")
                continue
            
            if tablero[movimiento] in ('X', 'O'):
                print("Error: Esa posición ya está ocupada.")
                continue
                
            tablero[movimiento] = turno
            movimientos += 1
            
            if _verificar_ganador(tablero, turno):
                _mostrar_tablero(tablero)
                print(f"¡Felicidades! El jugador {turno} ha ganado.")
                juego_terminado = True
            else:
                # Cambiar de turno
                turno = 'O' if turno == 'X' else 'X'
                
        except ValueError:
            print("Error: Ingrese un número válido.")
            continue
            
    input("\nPresione ENTER para volver al menú de Opciones...")


def menu_opciones():
    """Función principal del módulo de Opciones que ejecuta el menú."""
    
    while True:
        _limpiar_pantalla()
        print("================================")
        print("      APLICACIÓN: OPCIONES      ")
        print("================================")
        print("1. Generador de Contraseñas")
        print("2.Ta-Te-Ti (Usuario vs Usuario)")
        print("3. Volver al Menú Principal")
        print("--------------------------------")
        
        opcion = input("Seleccione una opción (1-3): ").strip()
        
        if opcion == '1':
            generador_contrasenas()
        elif opcion == '2':
            ta_te_ti_uvs_u()
        elif opcion == '3':
            _limpiar_pantalla()
            return # Regresa a la función que lo llamó (main.py)
        else:
            print("Opción no válida. Intente de nuevo.")
            input("Presione ENTER para continuar...")