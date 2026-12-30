import json


def read_pokemon_file(path_file):
    with open(path_file, 'r', encoding='utf-8') as file:
        return json.load(file)


def show_pokemon(pokemon_list):
    for pokemon in pokemon_list:
        print(
            f"Name: {pokemon['name']} - Type: {pokemon['type']} - Level: {pokemon['level']}")


def find_pokemon_by_type(pokemon_list, pokemon_type):
    filtered_pokemons = []
    for pokemon in pokemon_list:
        if pokemon['type'].lower() == pokemon_type.lower():
            filtered_pokemons.append(pokemon)

    show_pokemons_by_type(filtered_pokemons)


def show_pokemons_by_type(pokemon_list):
    print('=*=*=*=*=*=*=*=*=*=*=*=*=')
    if len(pokemon_list) > 0:
        print("Los pokemons encontrados: ")
        for pokemon in pokemon_list:
            print(f'{pokemon['name']}')
    else:
        print("Sin resultados.\n")

    print('=*=*=*=*=*=*=*=*=*=*=*=*=')


def pokemon_stats(pokemon_list, stats_set):
    if len(stats_set) > 0 and len(pokemon_list):
        for pokemon in pokemon_list:
            show_pokemon_stats(pokemon, stats_set)
    else:
        print('No se encontraron estadisticas')


def show_pokemon_stats(pokemon, stats_set):
    print(pokemon['name'].upper())
    for stat, value in pokemon['stats'].items():
        if stat in stats_set:
            print(f"{stat}: {value}")
    print("\n")


def group_by_type(pokemon_list):
    grouped_types = {}
    for pokemon in pokemon_list:
        pokemon_type = pokemon['type']
        pokemon_level = pokemon['level']
        if pokemon_type not in grouped_types:
            grouped_types[pokemon_type] = []

        grouped_types[pokemon_type].append(pokemon_level)
    return grouped_types


def calculate_average(grouped_types):
    for pokemon_type, levels in grouped_types.items():
        average = sum(levels) / len(levels)

        print(f'Tipo: {pokemon_type} → Promedio de nivel: {average:.1f}')


def main(path_file, filter_stats):
    try:
        pokemon_list = read_pokemon_file(path_file)
        print("Pokemons list")
        print("---------------")
        show_pokemon(pokemon_list)

        print("---------------")
        pokemon_type = input(
            "\nIngrese el tipo de pokemon que desea filtrar: ")
        find_pokemon_by_type(pokemon_list, pokemon_type)

        print("\nEstadisticas: ")
        print("---------------")
        pokemon_stats(pokemon_list, filter_stats)

        grouped_types = group_by_type(pokemon_list)
        print('\nPromedio:')
        calculate_average(grouped_types)
    except IOError:
        print("Lista vacia")


filter_stats = {'attack', 'defense', 'speed'}
path_file = './public/pokemons.json'
main(path_file, filter_stats)
