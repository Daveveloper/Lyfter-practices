# Mostrar menu
WARNING = '\033[91m'
RESET = '\033[0m'
SUCCESS = '\033[92m'


def show_menu():
    print("\n===== CALCULADORA =====")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Borrar resultado")
    print("6. Mostrar resultado")
    print("0. Salir")


def get_number():
    # Capturar el numero con el que se realizara la operacion
    # y en caso de ingresae un valor invalido lanzar una excepcion ValueError
    try:
        return float(input("Ingrese un número: "))
    except ValueError:
        raise ValueError("Debe ingresar un número válido.")


def calculate(current_number, option):
    # Realuza la operacion segun la opcion elegida por el usuario
    new_number = get_number()

    match option:
        case 1:
            return current_number + new_number

        case 2:
            return current_number - new_number

        case 3:
            return current_number * new_number

        case 4:
            return current_number / new_number


def calculator():
    current_number = 0

    while True:
        show_menu()

        try:
            option = int(input("Seleccione una opción: "))

            match option:
                case 0:
                    print(f"{SUCCESS}Saliendo de la calculadora...{RESET}")
                    break

                case 5:
                    current_number = 0
                    print(f"{WARNING}Resultado borrado.{RESET}")

                case 6:
                    print(
                        f"{SUCCESS}Resultado actual: {current_number}{RESET}")

                case 1 | 2 | 3 | 4:
                    current_number = calculate(current_number, option)
                    print(f"{SUCCESS}Nuevo resultado: {current_number}{RESET}")

                case _:
                    raise ValueError(f"{WARNING}Opción inválida.{RESET}")

        except ValueError as error:
            print(f"Error: {error}")

        except ZeroDivisionError:
            print(f"{WARNING}Error: No se puede dividir entre cero.{RESET}")


calculator()
