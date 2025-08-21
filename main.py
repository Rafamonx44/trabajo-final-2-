import sys
import os

# Añade el directorio 'src' al path de Python para permitir importaciones
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

def main():
    """
    Punto de entrada principal del programa.
    Verifica los argumentos de la línea de comandos y ejecuta la tarea correspondiente.
    """
    if len(sys.argv) < 2:
        print("\nError: Argumento no especificado.")
        print("Uso: python main.py <nombre_de_la_tarea>")
        print("Ejemplos:\n  python main.py examen_p1\n  python main.py examen_p2")
        return

    task_name = sys.argv[1]

    if task_name == "examen_p1":
        try:
            from examen_p1 import run_analysis
            print(f"Ejecutando la tarea '{task_name}'...\n")
            run_analysis()
        except ImportError:
            print(f"\nError: No se pudo encontrar el módulo para la tarea '{task_name}'.")
        except Exception as e:
            print(f"\nOcurrió un error inesperado: {e}")

    elif task_name == "examen_p2":
        try:
            from examen_p2 import run_analysis
            print(f"Ejecutando la tarea '{task_name}'...\n")
            run_analysis()
        except ImportError:
            print(f"\nError: No se pudo encontrar el módulo para la tarea '{task_name}'.")
        except Exception as e:
            print(f"\nOcurrió un error inesperado: {e}")

    else:
        print(f"\nError: Tarea desconocida -> '{task_name}'.")
        print("Las tareas disponibles son 'examen_p1' y 'examen_p2'.")

if __name__ == "__main__":
    main()
