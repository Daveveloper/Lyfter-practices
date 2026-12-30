import csv


def show_data(headers, values):
    if len(headers) > 0 and len(values) > 0:
        print(f"{headers[0]}: {values[0]}")
        print(f"{headers[1]}: {values[1]}")
        print(f"{headers[2]}: {values[2]}")
        print(f"{headers[3]}: {values[3]}\n")
    else:
        print("Sin resultados")


def read_csv(path):
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        headers = next(reader)
        for line in reader:
            show_data(headers, line)


def ask_esrb_classification(esrb):
    print(f"\nClasificacion ESRB: {esrb}\n")
    classification = input('Ingrese la clasificacion que desea ver: ')
    if classification in esrb:
        return classification
    else:
        print("Clasificacion invalida")
        return None


def show_classification_results(reader, classification):
    counter = 0
    for line in reader:
        if line['clasificacion'] == classification:
            counter += 1
            print(f"{line['nombre']}")

    print(f'Resultados encontrados: {counter}')
    if counter == 0:
        print('No se encontraron resultados')


def show_games_by_classification(path, esrb):
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        classification = ask_esrb_classification(esrb)
        if classification != None:
            show_classification_results(reader, classification)


def list_genres(reader):
    genres = {}
    for line in reader:
        genre = line['genero']
        if genre in genres:
            genres[genre] += 1
        else:
            genres[genre] = 1
    return genres


def print_genres(genres):
    print("- GENEROS ENCONTRADOS -")
    for key, value in genres.items():
        print(f"{key}: {value}")


def genre_counter(path):
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        genres = list_genres(reader)
        print_genres(genres)


def filter_by_developer(reader, developer):
    games = []
    for line in reader:
        if line['desarrollador'].lower() == developer.lower():
            games.append(line)

    return games


def show_filtered_games(games, developer):
    if len(games) == 0:
        print(f"No se encontraron videojuegos de {developer}")
    else:
        print(f"Videojuegos desarrollados por {developer}: ")

    for game in games:
        print(
            f"{game['nombre']} (clasificacion: {game['clasificacion']}, genero: {game['genero']})")


def games_by_developer(path):
    developer = input(
        "Ingrese el nombre del desarrollador por el que desea filtrar: ")

    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        games = filter_by_developer(reader, developer)
        show_filtered_games(games, developer)


file_path = './public/games.csv'
read_csv(file_path)

esrb_ratings = [
    "E",
    "E10+",
    "T",
    "M",
    "AO",
    "RP"
]

show_games_by_classification(file_path, esrb_ratings)

genre_counter(file_path)

games_by_developer(file_path)
