def ask_name():
    name = input("Ingrese su nombre: ")
    if name.isdigit():
        raise ValueError("El nombre no puede ser un numero")
    return name


def ask_age():
    try:
        age = int(input("Ingrese su edad: "))
        return age
    except ValueError:
        raise ValueError("Numero invalido.")


try:
    name = ask_name()
    age = ask_age()

    print(f"Hola {name}, su edad es {age}")

except ValueError as error:
    print(f"Ha ocurrido el siguiente error:\n {error}")

# _______________________________________________________


def convert_to_int(list):
    print("Resultado:\n")
    for element in list:
        try:
            number = int(element)
            print(f'"{element}" convertido a {number}')
        except ValueError:
            print(f"No se pudo convertir el elemento: {element}")

# USO


elements_list = ["1", "2", "Hola", "3", "4.5", "5"]
convert_to_int(elements_list)


# __________________________________________________________


def sum_values(list):
    accumulated = 0
    for value in list:
        try:
            number = float(value)
            print(f'{number} sumado correctamente.')
            accumulated += number
        except ValueError:
            print(f"Elemento invalido: {value}")

    print(f'Total de la suma: {accumulated}\n')


print("\nSumar valores\n")
my_list = ['10', 'manzana', '5.5', '3', 'n/a']
sum_values(my_list)
