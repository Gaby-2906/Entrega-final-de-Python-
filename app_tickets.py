import random
import os

# --- BASE DE DATOS EN MEMORIA (Simulación) ---
TICKETS_DB = {}

def _limpiar_pantalla():
    """Función para limpiar la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def alta_ticket():
    """Permite al usuario ingresar los detalles de un nuevo ticket."""
    _limpiar_pantalla()
    print("--- ALTA DE NUEVO TICKET ---")
    
    # 1. Recolección de datos
    nombre = input("Ingrese su Nombre: ").strip()
    sector = input("Ingrese su Sector: ").strip()
    asunto = input("Asunto del ticket: ").strip()
    problema = input("Descripción del problema: ").strip()

    # 2. Generación de número de ticket
    numero_ticket = random.randint(1000, 9999)
    while str(numero_ticket) in TICKETS_DB:
        numero_ticket = random.randint(1000, 9999)
    
    # 3. Almacenamiento
    TICKETS_DB[str(numero_ticket)] = {
        "nombre": nombre,
        "sector": sector,
        "asunto": asunto,
        "problema": problema
    }

    # 4. Mostrar ticket y leyenda
    print("\n" + "="*40)
    print("TICKET REGISTRADO CON ÉXITO")
    print(f"Número de Ticket: {numero_ticket}")
    print(f"Asunto: {asunto}")
    print(f"Problema: {problema[:50]}...")
    print("="*40)
    print("¡IMPORTANTE! Por favor, recuerde este número para futuras consultas.")
    
    # 5. Menú de retorno/continuación
    while True:
        opcion = input("\n¿Desea crear otro ticket? (S/N): ").upper().strip()
        if opcion == 'S':
            return 'ALTA'  # Regresa a la pantalla de alta
        elif opcion == 'N':
            return 'PRINCIPAL' # Regresa al menú principal del módulo
        else:
            print("Opción no válida. Ingrese 'S' o 'N'.")

def leer_ticket():
    """Permite al usuario buscar y ver los detalles de un ticket."""
    _limpiar_pantalla()
    print("---LECTURA DE TICKET ---")
    
    while True:
        numero_buscado = input("Ingrese el Número de Ticket a buscar (o 'N' para volver): ").strip()

        if numero_buscado.upper() == 'N':
            return 'PRINCIPAL'

        if numero_buscado in TICKETS_DB:
            ticket = TICKETS_DB[numero_buscado]
            print("\n" + "="*40)
            print(f"TICKET NÚMERO: {numero_buscado}")
            print(f"  Nombre: {ticket['nombre']}")
            print(f"  Sector: {ticket['sector']}")
            print(f"  Asunto: {ticket['asunto']}")
            print(f"  Problema:\n    {ticket['problema']}")
            print("="*40)
        else:
            print(f"Error: No se encontró un ticket con el número {numero_buscado}.")

        # Pregunta si desea leer otro ticket
        while True:
            opcion = input("\n¿Desea leer otro ticket? (S/N): ").upper().strip()
            if opcion == 'S':
                break # Sale del bucle interior para pedir otro número
            elif opcion == 'N':
                return 'PRINCIPAL' # Regresa al menú principal del módulo
            else:
                print("Opción no válida. Ingrese 'S' o 'N'.")

def menu_tickets():
    """Función principal del módulo de Tickets que ejecuta el menú."""
    
    accion = 'PRINCIPAL'
    while accion != 'SALIR':
        _limpiar_pantalla()
        print("================================")
        print("  SISTEMA DE GESTIÓN DE TICKETS ")
        print("================================")
        print("1. Alta ticket")
        print("2. Leer ticket")
        print("3. Salir al Menú Principal")
        print("--------------------------------")

        if accion == 'PRINCIPAL':
            opcion = input("Seleccione una opción (1-3): ").strip()
        elif accion == 'ALTA':
            opcion = '1' # Forzar el flujo de Alta
        else:
             opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == '1':
            accion = alta_ticket()
        elif opcion == '2':
            accion = leer_ticket()
        elif opcion == '3':
            confirmacion = input("¿Está seguro que desea salir de Tickets? (S/N): ").upper().strip()
            if confirmacion == 'S':
                accion = 'SALIR'
                break
            else:
                accion = 'PRINCIPAL'
        else:
            print("Opción no válida. Intente de nuevo.")
            input("Presione ENTER para continuar...")
            accion = 'PRINCIPAL'
    
    _limpiar_pantalla()