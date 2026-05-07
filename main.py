"""
=============================================================
 Calculadora por Consola — Interfaz Interactiva
 
 Permite al usuario realizar operaciones de suma, resta,
 multiplicación y división desde la terminal.
=============================================================
"""
from calculadora import Calculadora


def mostrar_menu():
    """Muestra el menú principal de la calculadora."""
    print("\n" + "=" * 45)
    print("        🧮  CALCULADORA  TDD  🧮")
    print("=" * 45)
    print("  [1]  Suma")
    print("  [2]  Resta")
    print("  [3]  Multiplicación")
    print("  [4]  División")
    print("  [0]  Salir")
    print("=" * 45)


def leer_numero(mensaje):
    """
    Solicita un número al usuario y lo convierte a int o float.

    Args:
        mensaje: texto a mostrar en la terminal.

    Returns:
        El valor numérico ingresado.

    Raises:
        ValueError: si el usuario ingresa texto no numérico.
    """
    entrada = input(mensaje)
    # Intentamos int primero, si falla probamos float
    try:
        return int(entrada)
    except ValueError:
        return float(entrada)  # lanza ValueError si no es numérico


def ejecutar():
    """Bucle principal de la calculadora interactiva."""
    calc = Calculadora()

    operaciones = {
        "1": ("Suma",           calc.sumar),
        "2": ("Resta",          calc.restar),
        "3": ("Multiplicación", calc.multiplicar),
        "4": ("División",       calc.dividir),
    }

    while True:
        mostrar_menu()
        opcion = input("  Selecciona una opción: ").strip()

        if opcion == "0":
            print("\n  ¡Hasta luego! 👋\n")
            break

        if opcion not in operaciones:
            print("\n  ⚠️  Opción no válida. Intenta de nuevo.")
            continue

        nombre, funcion = operaciones[opcion]
        print(f"\n  --- {nombre} ---")

        try:
            a = leer_numero("  Ingresa el primer valor:  ")
            b = leer_numero("  Ingresa el segundo valor: ")
            resultado = funcion(a, b)
            print(f"\n  ✅ Resultado: {resultado}")

        except TypeError as e:
            print(f"\n  ❌ Error de tipo: {e}")
        except ValueError as e:
            print(f"\n  ❌ Error de formato: {e}")
        except OverflowError as e:
            print(f"\n  ❌ Error de desbordamiento: {e}")
        except ZeroDivisionError as e:
            print(f"\n  ❌ Error aritmético: {e}")


if __name__ == "__main__":
    ejecutar()
