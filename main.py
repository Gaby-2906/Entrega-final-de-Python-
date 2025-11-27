# Importa las funciones principales de los módulos de la aplicación.
# NOTA: Estos archivos (app_tickets.py y app_opciones.py) 
# deben estar en la misma carpeta que main.py
from app_tickets import menu_tickets
from app_opciones import menu_opciones
import os

def _limpiar_pantalla():
    """Función para limpiar la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    """Función principal que actúa como el menú central y enlaza las dos mini aplicaciones."""
    while True:
        _limpiar_pantalla()
        print("==================================")
        print("  MENÚ PRINCIPAL DE APLICACIONES  ")
        print("==================================")
        print("1. Aplicación de Tickets (Obligatoria)")
        print("2. Aplicación de Opciones (Contraseñas/Ta-Te-Ti)")
        print("3.Salir del Programa")
        print("----------------------------------")
        
        opcion = input("Seleccione una aplicación para iniciar (1-3): ").strip()
        
        if opcion == '1':
            # Llama al menú principal del módulo de tickets
            menu_tickets()
        elif opcion == '2':
            # Llama al menú principal del módulo de opciones
            menu_opciones()
        elif opcion == '3':
            confirmacion = input("¿Está seguro que desea salir del programa completo? (S/N): ").upper().strip()
            if confirmacion == 'S':
                _limpiar_pantalla()
                print("Programa finalizado. ¡Adiós!")
                break
        else:
            print("Opción no válida. Intente de nuevo.")
            input("Presione ENTER para continuar...")

if __name__ == "__main__":
    main()